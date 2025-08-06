import express from 'express';
import { body, validationResult } from 'express-validator';
import { spawn } from 'child_process';
import pool from '../config/database.js';
import { checkUsageLimit } from '../middleware/auth.js';

const router = express.Router();

// Generate content
router.post('/generate', [
  body('type').notEmpty(),
  body('niche').notEmpty(),
  body('title').notEmpty(),
  body('keywords').isArray()
], checkUsageLimit, async (req, res) => {
  try {
    const errors = validationResult(req);
    if (!errors.isEmpty()) {
      return res.status(400).json({ errors: errors.array() });
    }

    const { type, niche, title, keywords } = req.body;
    const userId = req.user.id;

    // Get content type and niche from database
    const contentTypeResult = await pool.query(
      'SELECT id, name, prompt_template FROM content_types WHERE name = $1',
      [type]
    );

    const nicheResult = await pool.query(
      'SELECT id, name FROM niches WHERE name = $1',
      [niche]
    );

    if (contentTypeResult.rows.length === 0 || nicheResult.rows.length === 0) {
      return res.status(400).json({ error: 'Invalid content type or niche' });
    }

    const contentType = contentTypeResult.rows[0];
    const nicheData = nicheResult.rows[0];

    // Generate content using Python script
    const generatedContent = await generateContentWithPython({
      template: contentType.prompt_template,
      title,
      niche: nicheData.name,
      keywords: keywords.join(', ')
    });

    // Calculate word count
    const wordCount = generatedContent.split(/\s+/).length;

    // Save to database
    const result = await pool.query(
      'INSERT INTO generated_content (user_id, content_type_id, niche_id, title, content, parameters, word_count) VALUES ($1, $2, $3, $4, $5, $6, $7) RETURNING id, created_at',
      [
        userId,
        contentType.id,
        nicheData.id,
        title,
        generatedContent,
        JSON.stringify({ keywords }),
        wordCount
      ]
    );

    // Update user usage count
    await pool.query(
      'UPDATE users SET monthly_usage = monthly_usage + 1 WHERE id = $1',
      [userId]
    );

    res.json({
      id: result.rows[0].id,
      title,
      content: generatedContent,
      type: contentType.name,
      niche: nicheData.name,
      word_count: wordCount,
      created_at: result.rows[0].created_at
    });

  } catch (error) {
    console.error('Content generation error:', error);
    res.status(500).json({ error: 'Failed to generate content' });
  }
});

// Get user's generated content
router.get('/', async (req, res) => {
  try {
    const userId = req.user.id;
    const page = parseInt(req.query.page) || 1;
    const limit = parseInt(req.query.limit) || 10;
    const offset = (page - 1) * limit;

    const result = await pool.query(`
      SELECT 
        gc.id, gc.title, gc.content, gc.word_count, gc.created_at,
        ct.name as type, n.name as niche
      FROM generated_content gc
      JOIN content_types ct ON gc.content_type_id = ct.id
      JOIN niches n ON gc.niche_id = n.id
      WHERE gc.user_id = $1
      ORDER BY gc.created_at DESC
      LIMIT $2 OFFSET $3
    `, [userId, limit, offset]);

    // Get total count
    const countResult = await pool.query(
      'SELECT COUNT(*) FROM generated_content WHERE user_id = $1',
      [userId]
    );

    res.json({
      contents: result.rows,
      pagination: {
        page,
        limit,
        total: parseInt(countResult.rows[0].count),
        pages: Math.ceil(countResult.rows[0].count / limit)
      }
    });
  } catch (error) {
    console.error('Get content error:', error);
    res.status(500).json({ error: 'Server error' });
  }
});

// Delete content
router.delete('/:id', async (req, res) => {
  try {
    const contentId = req.params.id;
    const userId = req.user.id;

    const result = await pool.query(
      'DELETE FROM generated_content WHERE id = $1 AND user_id = $2 RETURNING id',
      [contentId, userId]
    );

    if (result.rows.length === 0) {
      return res.status(404).json({ error: 'Content not found' });
    }

    res.json({ message: 'Content deleted successfully' });
  } catch (error) {
    console.error('Delete content error:', error);
    res.status(500).json({ error: 'Server error' });
  }
});

// Get content types
router.get('/types', async (req, res) => {
  try {
    const result = await pool.query('SELECT name, description FROM content_types ORDER BY name');
    res.json({ types: result.rows });
  } catch (error) {
    console.error('Get content types error:', error);
    res.status(500).json({ error: 'Server error' });
  }
});

// Get niches
router.get('/niches', async (req, res) => {
  try {
    const result = await pool.query('SELECT name, description, keywords FROM niches ORDER BY name');
    res.json({ niches: result.rows });
  } catch (error) {
    console.error('Get niches error:', error);
    res.status(500).json({ error: 'Server error' });
  }
});

// Helper function to generate content using Python
const generateContentWithPython = (params) => {
  return new Promise((resolve, reject) => {
    const python = spawn('python3', [
      process.env.PYTHON_SCRIPT_PATH || './python/content_generator.py',
      JSON.stringify(params)
    ]);

    let data = '';
    let error = '';

    python.stdout.on('data', (chunk) => {
      data += chunk;
    });

    python.stderr.on('data', (chunk) => {
      error += chunk;
    });

    python.on('close', (code) => {
      if (code !== 0) {
        reject(new Error(`Python script failed: ${error}`));
      } else {
        try {
          const result = JSON.parse(data);
          resolve(result.content);
        } catch (parseError) {
          reject(new Error(`Failed to parse Python response: ${parseError.message}`));
        }
      }
    });
  });
};

export default router;