import express from 'express';
import pool from '../config/database.js';

const router = express.Router();

// Get user profile
router.get('/profile', async (req, res) => {
  try {
    const userId = req.user.id;
    
    const result = await pool.query(
      'SELECT id, email, first_name, last_name, subscription_tier, monthly_usage, usage_limit, created_at FROM users WHERE id = $1',
      [userId]
    );

    if (result.rows.length === 0) {
      return res.status(404).json({ error: 'User not found' });
    }

    const user = result.rows[0];

    res.json({
      user: {
        id: user.id,
        email: user.email,
        firstName: user.first_name,
        lastName: user.last_name,
        subscriptionTier: user.subscription_tier,
        usageCount: user.monthly_usage,
        usageLimit: user.usage_limit,
        createdAt: user.created_at
      }
    });
  } catch (error) {
    console.error('Get profile error:', error);
    res.status(500).json({ error: 'Server error' });
  }
});

// Update user profile
router.put('/profile', async (req, res) => {
  try {
    const userId = req.user.id;
    const { firstName, lastName } = req.body;

    const result = await pool.query(
      'UPDATE users SET first_name = $1, last_name = $2, updated_at = CURRENT_TIMESTAMP WHERE id = $3 RETURNING first_name, last_name',
      [firstName, lastName, userId]
    );

    res.json({
      message: 'Profile updated successfully',
      user: {
        firstName: result.rows[0].first_name,
        lastName: result.rows[0].last_name
      }
    });
  } catch (error) {
    console.error('Update profile error:', error);
    res.status(500).json({ error: 'Server error' });
  }
});

// Get user statistics
router.get('/stats', async (req, res) => {
  try {
    const userId = req.user.id;

    // Get content count by type
    const contentStats = await pool.query(`
      SELECT 
        ct.name as content_type,
        COUNT(gc.id) as count
      FROM generated_content gc
      JOIN content_types ct ON gc.content_type_id = ct.id
      WHERE gc.user_id = $1
      GROUP BY ct.name
      ORDER BY count DESC
    `, [userId]);

    // Get monthly usage stats
    const monthlyStats = await pool.query(`
      SELECT 
        DATE_TRUNC('month', created_at) as month,
        COUNT(*) as count
      FROM generated_content
      WHERE user_id = $1
      GROUP BY month
      ORDER BY month DESC
      LIMIT 12
    `, [userId]);

    res.json({
      contentByType: contentStats.rows,
      monthlyUsage: monthlyStats.rows
    });
  } catch (error) {
    console.error('Get stats error:', error);
    res.status(500).json({ error: 'Server error' });
  }
});

export default router;