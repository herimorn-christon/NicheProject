import pg from 'pg';
import dotenv from 'dotenv';

dotenv.config();

const { Pool } = pg;

const pool = new Pool({
  host: process.env.DB_HOST || 'localhost',
  port: parseInt(process.env.DB_PORT || '5432'),
  database: process.env.DB_NAME || 'ai_content_generator',
  user: process.env.DB_USER || 'postgres',
  password: process.env.DB_PASSWORD || 'herimorn',
  max: 20,
  idleTimeoutMillis: 30000,
  connectionTimeoutMillis: 2000,
});

// Test database connection
pool.on('connect', () => {
  console.log('✅ Connected to PostgreSQL database');
});

pool.on('error', (err) => {
  console.error('❌ PostgreSQL connection error:', err);
  process.exit(-1);
});

// Test initial connection
const testConnection = async () => {
  try {
    const client = await pool.connect();
    console.log('🔌 Database connection established successfully');
    client.release();
  } catch (err) {
    console.error('❌ Failed to connect to database:', err);
  }
};

testConnection();

export default pool;