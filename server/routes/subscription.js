import express from 'express';
import pool from '../config/database.js';

const router = express.Router();

// Get subscription plans
router.get('/plans', async (req, res) => {
  try {
    const result = await pool.query(
      'SELECT id, name, price, monthly_limit, features FROM subscription_plans ORDER BY price ASC'
    );

    res.json({
      plans: result.rows.map(plan => ({
        id: plan.id,
        name: plan.name,
        price: parseFloat(plan.price),
        limit: plan.monthly_limit,
        features: plan.features
      }))
    });
  } catch (error) {
    console.error('Get plans error:', error);
    res.status(500).json({ error: 'Server error' });
  }
});

// Upgrade subscription (simplified - in production, integrate with payment processor)
router.post('/upgrade', async (req, res) => {
  try {
    const { planId } = req.body;
    const userId = req.user.id;

    // Get plan details
    const planResult = await pool.query(
      'SELECT name, monthly_limit FROM subscription_plans WHERE id = $1',
      [planId]
    );

    if (planResult.rows.length === 0) {
      return res.status(404).json({ error: 'Plan not found' });
    }

    const plan = planResult.rows[0];

    // Update user subscription
    await pool.query(
      'UPDATE users SET subscription_tier = $1, usage_limit = $2, monthly_usage = 0 WHERE id = $3',
      [plan.name.toLowerCase(), plan.monthly_limit, userId]
    );

    res.json({
      message: 'Subscription upgraded successfully',
      plan: {
        name: plan.name,
        limit: plan.monthly_limit
      }
    });
  } catch (error) {
    console.error('Upgrade subscription error:', error);
    res.status(500).json({ error: 'Server error' });
  }
});

export default router;