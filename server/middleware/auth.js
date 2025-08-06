import jwt from 'jsonwebtoken';
import pool from '../config/database.js';

export const authenticateToken = async (req, res, next) => {
  const authHeader = req.headers['authorization'];
  const token = authHeader && authHeader.split(' ')[1];

  if (!token) {
    return res.status(401).json({ error: 'Access token required' });
  }

  try {
    const decoded = jwt.verify(token, process.env.JWT_SECRET);
    
    // Get user from database
    const result = await pool.query(
      'SELECT id, email, first_name, last_name, subscription_tier, monthly_usage, usage_limit FROM users WHERE id = $1',
      [decoded.userId]
    );

    if (result.rows.length === 0) {
      return res.status(401).json({ error: 'User not found' });
    }

    req.user = result.rows[0];
    next();
  } catch (error) {
    return res.status(403).json({ error: 'Invalid token' });
  }
};

export const checkUsageLimit = async (req, res, next) => {
  try {
    const userId = req.user.id;
    
    const result = await pool.query(
      'SELECT monthly_usage, usage_limit FROM users WHERE id = $1',
      [userId]
    );

    const user = result.rows[0];
    
    if (user.monthly_usage >= user.usage_limit) {
      return res.status(429).json({ 
        error: 'Monthly usage limit exceeded. Please upgrade your plan.' 
      });
    }

    next();
  } catch (error) {
    console.error('Error checking usage limit:', error);
    res.status(500).json({ error: 'Server error' });
  }
};