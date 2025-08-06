#!/usr/bin/env python3
"""
Production-Ready CNN Content Generator
Real machine learning implementation using TensorFlow/Keras
"""

import json
import sys
import os
import pickle
import numpy as np
import pandas as pd
from datetime import datetime
import re
import random
from typing import Dict, Any, List, Tuple

# ML and NLP imports
try:
    import tensorflow as tf
    from tensorflow.keras.models import Sequential, load_model
    from tensorflow.keras.layers import Embedding, Conv1D, GlobalMaxPooling1D, Dense, Dropout
    from tensorflow.keras.preprocessing.text import Tokenizer
    from tensorflow.keras.preprocessing.sequence import pad_sequences
    from sklearn.model_selection import train_test_split
    from sklearn.preprocessing import LabelEncoder
    import nltk
    from nltk.corpus import stopwords
    from nltk.tokenize import word_tokenize
    from nltk.stem import WordNetLemmatizer
except ImportError as e:
    print(json.dumps({"error": f"Missing ML dependencies: {e}. Run: python3 install_ml_dependencies.py"}))
    sys.exit(1)

class CNNContentGenerator:
    def __init__(self):
        self.model_path = 'python/models/cnn_content_model.h5'
        self.tokenizer_path = 'python/models/tokenizer.pkl'
        self.label_encoder_path = 'python/models/label_encoder.pkl'
        self.models_dir = 'python/models'
        
        # Ensure models directory exists
        os.makedirs(self.models_dir, exist_ok=True)
        
        # Initialize components
        self.model = None
        self.tokenizer = None
        self.label_encoder = None
        self.max_sequence_length = 100
        self.vocab_size = 10000
        
        # Download NLTK data
        self._download_nltk_data()
        
        # Initialize NLP tools
        self.lemmatizer = WordNetLemmatizer()
        try:
            self.stop_words = set(stopwords.words('english'))
        except:
            self.stop_words = set()
        
        # Training data for each niche
        self.training_data = self._get_training_data()
        
        # Content templates enhanced with ML insights
        self.ml_templates = self._get_ml_templates()
        
        # Load or train model
        self._initialize_model()

    def _download_nltk_data(self):
        """Download required NLTK data"""
        try:
            nltk.data.find('tokenizers/punkt')
        except LookupError:
            nltk.download('punkt', quiet=True)
        
        try:
            nltk.data.find('corpora/stopwords')
        except LookupError:
            nltk.download('stopwords', quiet=True)
        
        try:
            nltk.data.find('corpora/wordnet')
        except LookupError:
            nltk.download('wordnet', quiet=True)

    def _get_training_data(self) -> List[Tuple[str, str]]:
        """Generate training data for CNN model"""
        training_samples = [
            # Real Estate
            ("luxury property investment opportunity prime location market value", "Real Estate"),
            ("mortgage rates housing market property valuation real estate trends", "Real Estate"),
            ("commercial property investment residential real estate portfolio", "Real Estate"),
            ("property management rental income real estate development", "Real Estate"),
            ("home buying process property inspection market analysis", "Real Estate"),
            
            # Fitness
            ("workout routine strength training muscle building cardio exercise", "Fitness"),
            ("nutrition diet plan weight loss fitness goals healthy lifestyle", "Fitness"),
            ("gym equipment personal trainer fitness program exercise routine", "Fitness"),
            ("protein supplements muscle recovery fitness nutrition bodybuilding", "Fitness"),
            ("yoga meditation wellness fitness mental health exercise", "Fitness"),
            
            # Finance
            ("investment portfolio stock market financial planning wealth building", "Finance"),
            ("retirement savings 401k investment strategy financial advisor", "Finance"),
            ("cryptocurrency trading bitcoin investment digital assets", "Finance"),
            ("budgeting personal finance debt management financial freedom", "Finance"),
            ("tax planning investment returns compound interest financial growth", "Finance"),
            
            # Technology
            ("artificial intelligence machine learning software development", "Technology"),
            ("cloud computing cybersecurity data analytics digital transformation", "Technology"),
            ("mobile app development web development programming languages", "Technology"),
            ("blockchain technology cryptocurrency fintech innovation", "Technology"),
            ("internet of things smart devices automation technology trends", "Technology"),
            
            # Legal
            ("legal advice attorney lawyer law firm legal services", "Legal"),
            ("contract law business law corporate legal compliance", "Legal"),
            ("personal injury law medical malpractice legal representation", "Legal"),
            ("intellectual property patent trademark copyright law", "Legal"),
            ("criminal defense family law divorce legal proceedings", "Legal"),
            
            # Travel
            ("vacation destination travel guide tourism adventure travel", "Travel"),
            ("hotel booking flight deals travel planning vacation packages", "Travel"),
            ("backpacking travel budget travel solo travel group tours", "Travel"),
            ("luxury travel resort vacation cruise travel experiences", "Travel"),
            ("cultural travel food tourism local experiences travel tips", "Travel"),
            
            # Food
            ("recipe cooking techniques culinary arts food preparation", "Food"),
            ("restaurant review food critic dining experience cuisine", "Food"),
            ("healthy eating nutrition diet food lifestyle wellness", "Food"),
            ("baking pastry desserts cooking skills kitchen equipment", "Food"),
            ("food photography food blogging culinary creativity cooking", "Food"),
            
            # Business
            ("business strategy entrepreneurship startup business development", "Business"),
            ("marketing digital marketing social media business growth", "Business"),
            ("leadership management team building business operations", "Business"),
            ("sales strategy customer acquisition business revenue", "Business"),
            ("business analytics data driven decisions market research", "Business")
        ]
        
        # Expand training data with variations
        expanded_data = []
        for text, label in training_samples:
            expanded_data.append((text, label))
            # Add variations
            words = text.split()
            random.shuffle(words)
            expanded_data.append((" ".join(words[:len(words)//2]), label))
        
        return expanded_data

    def _get_ml_templates(self) -> Dict[str, Dict[str, List[str]]]:
        """ML-enhanced content templates"""
        return {
            "Real Estate": {
                "power_words": ["exclusive", "premium", "investment", "opportunity", "prime", "luxury"],
                "technical_terms": ["ROI", "cap rate", "appreciation", "equity", "market value", "cash flow"],
                "emotional_triggers": ["dream home", "financial freedom", "secure future", "wealth building"]
            },
            "Fitness": {
                "power_words": ["transform", "achieve", "strength", "endurance", "performance", "results"],
                "technical_terms": ["HIIT", "macros", "progressive overload", "muscle hypertrophy", "VO2 max"],
                "emotional_triggers": ["confidence", "energy", "vitality", "self-improvement", "wellness"]
            },
            "Finance": {
                "power_words": ["profitable", "secure", "growth", "wealth", "smart", "strategic"],
                "technical_terms": ["compound interest", "diversification", "asset allocation", "risk tolerance"],
                "emotional_triggers": ["financial freedom", "peace of mind", "retirement security", "prosperity"]
            },
            "Technology": {
                "power_words": ["innovative", "cutting-edge", "advanced", "revolutionary", "efficient", "scalable"],
                "technical_terms": ["API", "cloud-native", "machine learning", "blockchain", "IoT", "AI"],
                "emotional_triggers": ["future-ready", "competitive advantage", "digital transformation"]
            },
            "Legal": {
                "power_words": ["expert", "experienced", "trusted", "reliable", "professional", "comprehensive"],
                "technical_terms": ["litigation", "compliance", "due diligence", "jurisdiction", "precedent"],
                "emotional_triggers": ["protection", "justice", "peace of mind", "security", "advocacy"]
            },
            "Travel": {
                "power_words": ["amazing", "unforgettable", "authentic", "breathtaking", "adventure", "discovery"],
                "technical_terms": ["itinerary", "accommodation", "transportation", "cultural immersion"],
                "emotional_triggers": ["wanderlust", "memories", "exploration", "freedom", "adventure"]
            },
            "Food": {
                "power_words": ["delicious", "gourmet", "fresh", "artisanal", "flavorful", "exquisite"],
                "technical_terms": ["umami", "mise en place", "molecular gastronomy", "farm-to-table"],
                "emotional_triggers": ["comfort", "satisfaction", "indulgence", "nostalgia", "celebration"]
            },
            "Business": {
                "power_words": ["strategic", "profitable", "efficient", "innovative", "competitive", "scalable"],
                "technical_terms": ["KPI", "ROI", "market penetration", "value proposition", "synergy"],
                "emotional_triggers": ["success", "growth", "achievement", "leadership", "excellence"]
            }
        }

    def _preprocess_text(self, text: str) -> str:
        """Advanced text preprocessing"""
        # Convert to lowercase
        text = text.lower()
        
        # Remove special characters but keep spaces
        text = re.sub(r'[^a-zA-Z\s]', '', text)
        
        # Tokenize
        try:
            tokens = word_tokenize(text)
        except:
            tokens = text.split()
        
        # Remove stopwords and lemmatize
        processed_tokens = []
        for token in tokens:
            if token not in self.stop_words and len(token) > 2:
                try:
                    lemmatized = self.lemmatizer.lemmatize(token)
                    processed_tokens.append(lemmatized)
                except:
                    processed_tokens.append(token)
        
        return " ".join(processed_tokens)

    def _build_cnn_model(self) -> Sequential:
        """Build CNN model architecture"""
        model = Sequential([
            Embedding(
                input_dim=self.vocab_size,
                output_dim=128,
                input_length=self.max_sequence_length
            ),
            Conv1D(
                filters=64,
                kernel_size=5,
                activation='relu'
            ),
            GlobalMaxPooling1D(),
            Dense(64, activation='relu'),
            Dropout(0.5),
            Dense(32, activation='relu'),
            Dropout(0.3),
            Dense(len(set([label for _, label in self.training_data])), activation='softmax')
        ])
        
        model.compile(
            optimizer='adam',
            loss='sparse_categorical_crossentropy',
            metrics=['accuracy']
        )
        
        return model

    def _train_model(self):
        """Train the CNN model"""
        print("Training CNN model for niche prediction...")
        
        # Prepare training data
        texts = [self._preprocess_text(text) for text, _ in self.training_data]
        labels = [label for _, label in self.training_data]
        
        # Initialize and fit tokenizer
        self.tokenizer = Tokenizer(num_words=self.vocab_size, oov_token='<OOV>')
        self.tokenizer.fit_on_texts(texts)
        
        # Convert texts to sequences
        sequences = self.tokenizer.texts_to_sequences(texts)
        X = pad_sequences(sequences, maxlen=self.max_sequence_length)
        
        # Encode labels
        self.label_encoder = LabelEncoder()
        y = self.label_encoder.fit_transform(labels)
        
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.2, random_state=42, stratify=y
        )
        
        # Build and train model
        self.model = self._build_cnn_model()
        
        # Train with validation
        history = self.model.fit(
            X_train, y_train,
            epochs=20,
            batch_size=16,
            validation_data=(X_test, y_test),
            verbose=1
        )
        
        # Evaluate model
        test_loss, test_accuracy = self.model.evaluate(X_test, y_test, verbose=0)
        print(f"Model trained successfully! Test accuracy: {test_accuracy:.4f}")
        
        # Save model and components
        self.model.save(self.model_path)
        
        with open(self.tokenizer_path, 'wb') as f:
            pickle.dump(self.tokenizer, f)
        
        with open(self.label_encoder_path, 'wb') as f:
            pickle.dump(self.label_encoder, f)

    def _load_model(self):
        """Load pre-trained model"""
        try:
            self.model = load_model(self.model_path)
            
            with open(self.tokenizer_path, 'rb') as f:
                self.tokenizer = pickle.load(f)
            
            with open(self.label_encoder_path, 'rb') as f:
                self.label_encoder = pickle.load(f)
            
            print("Pre-trained CNN model loaded successfully!")
            return True
        except Exception as e:
            print(f"Could not load pre-trained model: {e}")
            return False

    def _initialize_model(self):
        """Initialize or load the CNN model"""
        if not self._load_model():
            self._train_model()

    def predict_niche_context(self, text: str) -> Tuple[str, float]:
        """Use CNN to predict optimal niche context"""
        if not self.model or not self.tokenizer:
            return "Business", 0.5
        
        # Preprocess input
        processed_text = self._preprocess_text(text)
        sequence = self.tokenizer.texts_to_sequences([processed_text])
        padded_sequence = pad_sequences(sequence, maxlen=self.max_sequence_length)
        
        # Predict
        prediction = self.model.predict(padded_sequence, verbose=0)
        predicted_class_idx = np.argmax(prediction[0])
        confidence = float(np.max(prediction[0]))
        
        # Get niche name
        predicted_niche = self.label_encoder.inverse_transform([predicted_class_idx])[0]
        
        return predicted_niche, confidence

    def generate_ml_enhanced_content(self, params: Dict[str, Any]) -> str:
        """Generate content using ML insights"""
        title = params.get('title', 'Professional Content')
        niche = params.get('niche', 'Business')
        keywords = params.get('keywords', '').split(', ') if params.get('keywords') else []
        content_type = params.get('template', 'Blog Post')
        
        # Use CNN to predict optimal niche context
        input_text = f"{title} {' '.join(keywords)}"
        predicted_niche, confidence = self.predict_niche_context(input_text)
        
        # Use predicted niche if confidence is high
        if confidence > 0.7:
            effective_niche = predicted_niche
            ml_insight = f"[ML Insight: CNN predicted '{predicted_niche}' niche with {confidence:.2f} confidence]"
        else:
            effective_niche = niche
            ml_insight = f"[ML Insight: Using specified niche '{niche}', CNN confidence was {confidence:.2f}]"
        
        # Get ML-enhanced templates
        niche_templates = self.ml_templates.get(effective_niche, self.ml_templates["Business"])
        
        # Generate content based on type
        if 'blog' in content_type.lower():
            content = self._generate_ml_blog_post(title, effective_niche, keywords, niche_templates)
        elif 'product' in content_type.lower():
            content = self._generate_ml_product_description(title, effective_niche, keywords, niche_templates)
        elif 'social' in content_type.lower():
            content = self._generate_ml_social_post(title, effective_niche, keywords, niche_templates)
        elif 'youtube' in content_type.lower():
            content = self._generate_ml_youtube_script(title, effective_niche, keywords, niche_templates)
        elif 'email' in content_type.lower():
            content = self._generate_ml_email_newsletter(title, effective_niche, keywords, niche_templates)
        else:
            content = self._generate_ml_blog_post(title, effective_niche, keywords, niche_templates)
        
        # Add ML insight footer
        content += f"\n\n---\n{ml_insight}"
        
        return content

    def _generate_ml_blog_post(self, title: str, niche: str, keywords: List[str], templates: Dict) -> str:
        """Generate ML-enhanced blog post"""
        power_words = random.sample(templates["power_words"], min(3, len(templates["power_words"])))
        technical_terms = random.sample(templates["technical_terms"], min(2, len(templates["technical_terms"])))
        emotional_triggers = random.sample(templates["emotional_triggers"], min(2, len(templates["emotional_triggers"])))
        
        content = f"""# {title}

## Introduction

In today's {random.choice(power_words)} {niche.lower()} landscape, understanding {title.lower()} has become crucial for achieving {random.choice(emotional_triggers)}. This comprehensive guide leverages advanced insights to help you master the key concepts that drive success.

## Core Concepts and {random.choice(technical_terms).title()}

The foundation of {title.lower()} lies in understanding how {random.choice(technical_terms)} impacts your overall strategy. Industry leaders consistently emphasize the importance of {random.choice(power_words)} approaches that deliver measurable results.

### Key Strategies:

1. **{random.choice(power_words).title()} Implementation**: Focus on {random.choice(technical_terms)} to maximize your {niche.lower()} outcomes
2. **Data-Driven Approach**: Utilize analytics and insights to guide your decision-making process
3. **{random.choice(emotional_triggers).title()}**: Build strategies that resonate with your target audience

## Advanced Techniques

For professionals seeking {random.choice(emotional_triggers)}, implementing {random.choice(technical_terms)} becomes essential. The most successful {niche.lower()} experts understand that {random.choice(power_words)} execution requires both technical knowledge and strategic thinking.

### Best Practices:

- Leverage {random.choice(technical_terms)} for competitive advantage
- Focus on {random.choice(emotional_triggers)} to drive engagement
- Implement {random.choice(power_words)} solutions that scale

## Conclusion

Mastering {title.lower()} in the {niche.lower()} industry requires a combination of {random.choice(technical_terms)}, {random.choice(power_words)} execution, and a deep understanding of what drives {random.choice(emotional_triggers)}. By implementing these strategies, you'll be well-positioned for long-term success.

Ready to take your {niche.lower()} expertise to the next level? Start implementing these {random.choice(power_words)} strategies today and experience the transformation firsthand."""

        return content

    def _generate_ml_product_description(self, title: str, niche: str, keywords: List[str], templates: Dict) -> str:
        """Generate ML-enhanced product description"""
        power_words = random.sample(templates["power_words"], min(2, len(templates["power_words"])))
        technical_terms = random.sample(templates["technical_terms"], min(2, len(templates["technical_terms"])))
        emotional_triggers = random.sample(templates["emotional_triggers"], min(2, len(templates["emotional_triggers"])))
        
        content = f"""## {title}

Experience the {random.choice(power_words)} solution that's transforming the {niche.lower()} industry. {title} delivers {random.choice(emotional_triggers)} through {random.choice(technical_terms)} and innovative design.

### Key Features:
- **{random.choice(power_words).title()} Performance**: Advanced {random.choice(technical_terms)} for superior results
- **User-Centric Design**: Built with {random.choice(emotional_triggers)} in mind
- **Industry-Leading Quality**: Trusted by {niche.lower()} professionals worldwide
- **{random.choice(technical_terms).title()} Integration**: Seamless compatibility with existing systems

### Why Choose {title}?

Our {random.choice(power_words)} approach to {niche.lower()} solutions ensures you get the {random.choice(emotional_triggers)} you deserve. With proven {random.choice(technical_terms)} and exceptional performance, {title} stands out as the preferred choice for discerning professionals.

### Benefits:
✓ Enhanced {random.choice(emotional_triggers)}
✓ Improved {random.choice(technical_terms)} efficiency  
✓ {random.choice(power_words).title()} results you can measure
✓ Professional-grade reliability

**Ready to experience the difference?** Join thousands of satisfied customers who have transformed their {niche.lower()} operations with {title}. Order now and discover why industry experts choose our {random.choice(power_words)} solution."""

        return content

    def _generate_ml_social_post(self, title: str, niche: str, keywords: List[str], templates: Dict) -> str:
        """Generate ML-enhanced social media post"""
        power_words = random.sample(templates["power_words"], min(2, len(templates["power_words"])))
        emotional_triggers = random.sample(templates["emotional_triggers"], min(1, len(templates["emotional_triggers"])))
        
        formats = [
            f"🚀 {random.choice(power_words).title()} tip for {niche} professionals:\n\n{title} is the key to achieving {random.choice(emotional_triggers)}. Here's what you need to know...\n\n💡 Pro insight: Focus on {random.choice(power_words)} implementation for maximum impact.\n\n#{niche.replace(' ', '')} #Success #Growth",
            
            f"🎯 Question for the {niche} community:\n\nWhat's your experience with {title.lower()}?\n\nIn my experience, the most {random.choice(power_words)} approach involves {random.choice(emotional_triggers)}.\n\nShare your thoughts! 👇\n\n#{niche.replace(' ', '')} #Community",
            
            f"📊 {niche} insight:\n\n{title} can significantly impact your {random.choice(emotional_triggers)}. The key? {random.choice(power_words).title()} execution.\n\nWhat's your strategy? 🤔\n\n#{niche.replace(' ', '')} #Strategy #Professional"
        ]
        
        return random.choice(formats)

    def _generate_ml_youtube_script(self, title: str, niche: str, keywords: List[str], templates: Dict) -> str:
        """Generate ML-enhanced YouTube script"""
        power_words = random.sample(templates["power_words"], min(2, len(templates["power_words"])))
        technical_terms = random.sample(templates["technical_terms"], min(2, len(templates["technical_terms"])))
        emotional_triggers = random.sample(templates["emotional_triggers"], min(2, len(templates["emotional_triggers"])))
        
        content = f"""# YouTube Script: {title}

## HOOK (0-15 seconds)
"If you're struggling with {title.lower()} in {niche.lower()}, this {random.choice(power_words)} strategy will change everything for you."

## INTRODUCTION (15-45 seconds)
"Welcome back to the channel! Today we're diving deep into {title.lower()} and how it can transform your {niche.lower()} results. By the end of this video, you'll have a clear roadmap for achieving {random.choice(emotional_triggers)}."

## MAIN CONTENT (45 seconds - 8 minutes)

### Point 1: The Foundation
"Let's start with the {random.choice(power_words)} fundamentals of {title.lower()}. In {niche.lower()}, understanding {random.choice(technical_terms)} is absolutely crucial for success."

### Point 2: {random.choice(power_words).title()} Implementation
"Now, here's the {random.choice(power_words)} part - how you actually implement this in your {niche.lower()} workflow. The secret is {random.choice(technical_terms)} combined with {random.choice(emotional_triggers)}."

### Point 3: Advanced Strategy
"For those ready to take it to the next level, this {random.choice(power_words)} technique will set you apart in the {niche.lower()} space and deliver the {random.choice(emotional_triggers)} you're looking for."

## CALL TO ACTION (Final 30 seconds)
"If this helped you understand {title.lower()} better, smash that like button and subscribe for more {random.choice(power_words)} {niche.lower()} content. What's your biggest challenge with {title.lower()}? Let me know in the comments!"

## VIDEO DESCRIPTION
"In this video, we explore {title.lower()} and its impact on {niche.lower()} success. Perfect for professionals seeking {random.choice(emotional_triggers)} through {random.choice(power_words)} strategies.

Key topics:
- {title} fundamentals
- {random.choice(technical_terms).title()} implementation  
- {random.choice(power_words).title()} techniques
- Achieving {random.choice(emotional_triggers)}

Keywords: {', '.join(keywords) if keywords else f'{niche.lower()}, {random.choice(power_words)}, {random.choice(technical_terms)}'}"
"""

        return content

    def _generate_ml_email_newsletter(self, title: str, niche: str, keywords: List[str], templates: Dict) -> str:
        """Generate ML-enhanced email newsletter"""
        power_words = random.sample(templates["power_words"], min(2, len(templates["power_words"])))
        technical_terms = random.sample(templates["technical_terms"], min(2, len(templates["technical_terms"])))
        emotional_triggers = random.sample(templates["emotional_triggers"], min(2, len(templates["emotional_triggers"])))
        
        content = f"""Subject: Your {niche} Update: {random.choice(power_words).title()} Insights on {title}

# {title} - Your Weekly {niche} Newsletter

Hello there!

Hope you're having a {random.choice(power_words)} week! This week, we're focusing on {title.lower()} and how it's creating {random.choice(emotional_triggers)} for {niche.lower()} professionals worldwide.

## 🚀 This Week's {random.choice(power_words).title()} Highlights

Our team has been analyzing the latest {niche.lower()} trends, and here's what caught our attention:

- **{random.choice(technical_terms).title()} Innovation**: New developments that are reshaping how we approach {title.lower()}
- **{random.choice(emotional_triggers).title()} Focus**: Why leading professionals prioritize {random.choice(power_words)} strategies
- **Market Insights**: How {random.choice(technical_terms)} is driving {niche.lower()} transformation

## 💡 {random.choice(power_words).title()} Tip of the Week

Remember: {random.choice(emotional_triggers)} in {niche.lower()} comes from consistent application of {random.choice(technical_terms)} principles. Small, {random.choice(power_words)} actions compound into significant results.

## 📈 Trending in {niche}

The most successful {niche.lower()} professionals are focusing on:
1. {random.choice(technical_terms).title()} optimization
2. {random.choice(emotional_triggers).title()}-driven strategies  
3. {random.choice(power_words).title()} implementation techniques

## 🎯 Action Item

This week, try implementing one {random.choice(power_words)} strategy related to {title.lower()}. Focus on {random.choice(technical_terms)} and measure your progress toward {random.choice(emotional_triggers)}.

---

That's all for this week! Keep pushing forward in your {niche.lower()} journey.

Best regards,
The {random.choice(power_words).title()} {niche} Team

P.S. Reply and let us know what {niche.lower()} topics you'd like us to cover next! We love hearing from our {random.choice(power_words)} community."""

        return content

def main():
    """Main function to handle command line arguments"""
    if len(sys.argv) != 2:
        print(json.dumps({"error": "Usage: python ml_content_generator.py '<json_params>'"}))
        sys.exit(1)
    
    try:
        params = json.loads(sys.argv[1])
        generator = CNNContentGenerator()
        content = generator.generate_ml_enhanced_content(params)
        
        result = {
            "content": content,
            "word_count": len(content.split()),
            "generated_at": datetime.now().isoformat(),
            "ml_enhanced": True,
            "model_type": "CNN"
        }
        
        print(json.dumps(result))
        
    except json.JSONDecodeError:
        print(json.dumps({"error": "Invalid JSON parameters"}))
        sys.exit(1)
    except Exception as e:
        print(json.dumps({"error": f"ML content generation failed: {str(e)}"}))
        sys.exit(1)

if __name__ == "__main__":
    main()