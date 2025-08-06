import pool from '../config/database.js';

const createTables = async () => {
  try {
    console.log('🔄 Creating database tables...');

    // Users table
    await pool.query(`
      CREATE TABLE IF NOT EXISTS users (
        id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
        email VARCHAR(255) UNIQUE NOT NULL,
        password_hash VARCHAR(255) NOT NULL,
        first_name VARCHAR(100) NOT NULL,
        last_name VARCHAR(100) NOT NULL,
        subscription_tier VARCHAR(20) DEFAULT 'free',
        monthly_usage INTEGER DEFAULT 0,
        usage_limit INTEGER DEFAULT 50,
        created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
        updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
      )
    `);

    // Content types table
    await pool.query(`
      CREATE TABLE IF NOT EXISTS content_types (
        id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
        name VARCHAR(100) NOT NULL,
        description TEXT,
        prompt_template TEXT NOT NULL,
        created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
      )
    `);

    // Niches table
    await pool.query(`
      CREATE TABLE IF NOT EXISTS niches (
        id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
        name VARCHAR(100) NOT NULL,
        description TEXT,
        keywords TEXT[],
        created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
      )
    `);

    // Generated content table
    await pool.query(`
      CREATE TABLE IF NOT EXISTS generated_content (
        id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
        user_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
        content_type_id UUID NOT NULL REFERENCES content_types(id),
        niche_id UUID NOT NULL REFERENCES niches(id),
        title VARCHAR(255) NOT NULL,
        content TEXT NOT NULL,
        parameters JSONB,
        word_count INTEGER,
        created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
      )
    `);

    // Subscription plans table
    await pool.query(`
      CREATE TABLE IF NOT EXISTS subscription_plans (
        id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
        name VARCHAR(100) NOT NULL,
        price DECIMAL(10,2) NOT NULL,
        monthly_limit INTEGER NOT NULL,
        features TEXT[],
        created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
      )
    `);

    console.log('✅ Database tables created successfully');
    
    // Insert default data
    await insertDefaultData();
    
  } catch (error) {
    console.error('❌ Error creating database tables:', error);
    process.exit(1);
  }
};

const insertDefaultData = async () => {
  try {
    console.log('🔄 Inserting default data...');

    // Insert default content types
    await pool.query(`
      INSERT INTO content_types (name, description, prompt_template) VALUES
      ('Blog Post', 'Long-form blog articles', 'Write a comprehensive blog post about {topic} in the {niche} niche. Include an engaging introduction, detailed body paragraphs, and a strong conclusion. Target keywords: {keywords}'),
      ('Product Description', 'E-commerce product descriptions', 'Create a compelling product description for {title} in the {niche} market. Highlight key features, benefits, and target keywords: {keywords}'),
      ('Social Media Post', 'Social media content', 'Create an engaging social media post about {topic} for the {niche} audience. Include relevant hashtags and make it shareable. Keywords: {keywords}'),
      ('YouTube Script', 'Video content scripts', 'Write a YouTube video script about {topic} in the {niche} niche. Include hook, main content, and call-to-action. Keywords: {keywords}'),
      ('Email Newsletter', 'Email marketing content', 'Create an email newsletter about {topic} for {niche} subscribers. Include subject line, engaging content, and clear CTA. Keywords: {keywords}')
      ON CONFLICT DO NOTHING
    `);

    // Insert default niches
    await pool.query(`
      INSERT INTO niches (name, description, keywords) VALUES
      ('Real Estate', 'Property buying, selling, and investing', ARRAY['property', 'real estate', 'investment', 'mortgage', 'housing']),
      ('Fitness', 'Health, wellness, and exercise', ARRAY['fitness', 'workout', 'health', 'nutrition', 'exercise']),
      ('Finance', 'Personal finance and investing', ARRAY['finance', 'money', 'investment', 'savings', 'budget']),
      ('Technology', 'Tech news, reviews, and tutorials', ARRAY['technology', 'software', 'gadgets', 'innovation', 'digital']),
      ('Legal', 'Legal advice and services', ARRAY['legal', 'law', 'attorney', 'lawyer', 'legal advice']),
      ('Travel', 'Travel guides and experiences', ARRAY['travel', 'vacation', 'destination', 'tourism', 'adventure']),
      ('Food', 'Cooking, recipes, and dining', ARRAY['food', 'recipe', 'cooking', 'restaurant', 'cuisine']),
      ('Business', 'Entrepreneurship and business tips', ARRAY['business', 'entrepreneur', 'startup', 'marketing', 'growth'])
      ON CONFLICT DO NOTHING
    `);

    // Insert subscription plans
    await pool.query(`
      INSERT INTO subscription_plans (name, price, monthly_limit, features) VALUES
      ('Free', 0.00, 50, ARRAY['50 content pieces per month', 'Basic templates', 'Email support']),
      ('Pro', 29.99, 200, ARRAY['200 content pieces per month', 'Advanced templates', 'Priority support', 'Custom niches']),
      ('Business', 99.99, 1000, ARRAY['1000 content pieces per month', 'All templates', '24/7 support', 'Custom niches', 'API access', 'Team collaboration'])
      ON CONFLICT DO NOTHING
    `);

    console.log('✅ Default data inserted successfully');
    
  } catch (error) {
    console.error('❌ Error inserting default data:', error);
  }
};

// Run the setup
createTables().finally(() => {
  process.exit(0);
});