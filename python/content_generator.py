#!/usr/bin/env python3
"""
AI Content Generator - Python Script
Self-contained content generation without external APIs
"""

import json
import sys
import random
import re
from typing import Dict, Any, List
from datetime import datetime

class ContentGenerator:
    def __init__(self):
        self.content_structures = {
            'Blog Post': self.generate_blog_post,
            'Product Description': self.generate_product_description,
            'Social Media Post': self.generate_social_media_post,
            'YouTube Script': self.generate_youtube_script,
            'Email Newsletter': self.generate_email_newsletter
        }
        
        self.niche_vocabularies = {
            'Real Estate': {
                'terms': ['property', 'investment', 'mortgage', 'listing', 'market value', 'equity', 'appreciation', 'location', 'square footage', 'amenities'],
                'phrases': ['prime location', 'competitive market', 'investment opportunity', 'property value', 'market trends', 'real estate portfolio']
            },
            'Fitness': {
                'terms': ['workout', 'exercise', 'nutrition', 'strength training', 'cardio', 'muscle building', 'weight loss', 'endurance', 'flexibility', 'recovery'],
                'phrases': ['fitness goals', 'healthy lifestyle', 'workout routine', 'muscle development', 'cardiovascular health', 'nutritional balance']
            },
            'Finance': {
                'terms': ['investment', 'portfolio', 'returns', 'risk management', 'savings', 'budgeting', 'compound interest', 'diversification', 'assets', 'liabilities'],
                'phrases': ['financial planning', 'wealth building', 'investment strategy', 'financial freedom', 'market analysis', 'risk assessment']
            },
            'Technology': {
                'terms': ['innovation', 'software', 'hardware', 'digital transformation', 'automation', 'AI', 'cloud computing', 'cybersecurity', 'data analytics', 'user experience'],
                'phrases': ['cutting-edge technology', 'digital solutions', 'tech innovation', 'technological advancement', 'digital ecosystem', 'tech stack']
            },
            'Legal': {
                'terms': ['compliance', 'regulation', 'litigation', 'contract', 'jurisdiction', 'precedent', 'statute', 'counsel', 'advocacy', 'due diligence'],
                'phrases': ['legal framework', 'regulatory compliance', 'legal strategy', 'risk mitigation', 'legal proceedings', 'contractual obligations']
            },
            'Travel': {
                'terms': ['destination', 'itinerary', 'accommodation', 'transportation', 'culture', 'adventure', 'exploration', 'hospitality', 'tourism', 'experience'],
                'phrases': ['travel experience', 'cultural immersion', 'adventure travel', 'luxury accommodation', 'travel planning', 'destination guide']
            },
            'Food': {
                'terms': ['ingredients', 'cuisine', 'flavor', 'cooking technique', 'recipe', 'nutrition', 'preparation', 'seasoning', 'presentation', 'dining'],
                'phrases': ['culinary experience', 'gourmet cooking', 'flavor profile', 'cooking method', 'food presentation', 'dining experience']
            },
            'Business': {
                'terms': ['strategy', 'growth', 'revenue', 'market share', 'competition', 'innovation', 'efficiency', 'scalability', 'customer acquisition', 'ROI'],
                'phrases': ['business strategy', 'market opportunity', 'competitive advantage', 'business growth', 'operational efficiency', 'customer value']
            }
        }

    def generate_content(self, params: Dict[str, Any]) -> str:
        """Main content generation method"""
        content_type = self.extract_content_type(params.get('template', ''))
        
        if content_type in self.content_structures:
            return self.content_structures[content_type](params)
        else:
            return self.generate_generic_content(params)

    def extract_content_type(self, template: str) -> str:
        """Extract content type from template"""
        for content_type in self.content_structures.keys():
            if content_type.lower() in template.lower():
                return content_type
        return 'Generic'

    def get_niche_context(self, niche: str) -> Dict[str, List[str]]:
        """Get vocabulary and phrases for specific niche"""
        return self.niche_vocabularies.get(niche, {
            'terms': ['industry', 'professional', 'expertise', 'solution', 'service'],
            'phrases': ['industry standard', 'professional service', 'expert solution', 'quality assurance', 'customer satisfaction']
        })

    def generate_blog_post(self, params: Dict[str, Any]) -> str:
        """Generate a comprehensive blog post"""
        title = params.get('title', 'Industry Insights')
        niche = params.get('niche', 'Business')
        keywords = params.get('keywords', '').split(', ') if params.get('keywords') else []
        
        niche_context = self.get_niche_context(niche)
        
        # Blog post structure
        sections = [
            f"# {title}",
            "",
            self.generate_introduction(title, niche, niche_context),
            "",
            self.generate_main_content_sections(title, niche, niche_context, keywords),
            "",
            self.generate_conclusion(title, niche),
            "",
            self.generate_call_to_action(niche)
        ]
        
        return "\n".join(sections)

    def generate_product_description(self, params: Dict[str, Any]) -> str:
        """Generate compelling product description"""
        title = params.get('title', 'Premium Product')
        niche = params.get('niche', 'Business')
        keywords = params.get('keywords', '').split(', ') if params.get('keywords') else []
        
        niche_context = self.get_niche_context(niche)
        
        sections = [
            f"## {title}",
            "",
            self.generate_product_hook(title, niche),
            "",
            "### Key Features:",
            self.generate_feature_list(niche_context, keywords),
            "",
            "### Benefits:",
            self.generate_benefits_list(niche, niche_context),
            "",
            "### Why Choose This Product?",
            self.generate_product_differentiators(niche, niche_context),
            "",
            self.generate_product_cta()
        ]
        
        return "\n".join(sections)

    def generate_social_media_post(self, params: Dict[str, Any]) -> str:
        """Generate engaging social media content"""
        title = params.get('title', 'Industry Update')
        niche = params.get('niche', 'Business')
        keywords = params.get('keywords', '').split(', ') if params.get('keywords') else []
        
        niche_context = self.get_niche_context(niche)
        
        # Choose random social media format
        formats = ['tip', 'question', 'fact', 'inspiration', 'behind_scenes']
        chosen_format = random.choice(formats)
        
        return self.generate_social_content_by_format(chosen_format, title, niche, niche_context, keywords)

    def generate_youtube_script(self, params: Dict[str, Any]) -> str:
        """Generate YouTube video script"""
        title = params.get('title', 'Industry Guide')
        niche = params.get('niche', 'Business')
        keywords = params.get('keywords', '').split(', ') if params.get('keywords') else []
        
        niche_context = self.get_niche_context(niche)
        
        sections = [
            f"# YouTube Script: {title}",
            "",
            "## HOOK (0-15 seconds)",
            self.generate_youtube_hook(title, niche),
            "",
            "## INTRODUCTION (15-45 seconds)",
            self.generate_youtube_intro(title, niche),
            "",
            "## MAIN CONTENT (45 seconds - 8 minutes)",
            self.generate_youtube_main_content(title, niche, niche_context, keywords),
            "",
            "## CALL TO ACTION (Final 30 seconds)",
            self.generate_youtube_cta(niche),
            "",
            "## VIDEO DESCRIPTION",
            self.generate_youtube_description(title, niche, keywords)
        ]
        
        return "\n".join(sections)

    def generate_email_newsletter(self, params: Dict[str, Any]) -> str:
        """Generate email newsletter content"""
        title = params.get('title', 'Weekly Update')
        niche = params.get('niche', 'Business')
        keywords = params.get('keywords', '').split(', ') if params.get('keywords') else []
        
        niche_context = self.get_niche_context(niche)
        
        sections = [
            f"Subject: {self.generate_email_subject(title, niche)}",
            "",
            f"# {title}",
            "",
            self.generate_email_greeting(),
            "",
            self.generate_email_main_content(title, niche, niche_context, keywords),
            "",
            self.generate_email_sections(niche, niche_context),
            "",
            self.generate_email_closing(niche)
        ]
        
        return "\n".join(sections)

    # Helper methods for content generation

    def generate_introduction(self, title: str, niche: str, context: Dict[str, List[str]]) -> str:
        intros = [
            f"In today's rapidly evolving {niche.lower()} landscape, understanding {title.lower()} has become more crucial than ever. This comprehensive guide explores the key aspects that professionals and enthusiasts need to know.",
            f"The {niche.lower()} industry continues to transform, and {title.lower()} plays a pivotal role in this evolution. Let's dive deep into what makes this topic so important.",
            f"Whether you're new to {niche.lower()} or looking to expand your knowledge, {title.lower()} represents a fundamental concept that can significantly impact your success."
        ]
        return random.choice(intros)

    def generate_main_content_sections(self, title: str, niche: str, context: Dict[str, List[str]], keywords: List[str]) -> str:
        sections = []
        
        # Section 1: Understanding the Basics
        sections.append("## Understanding the Fundamentals")
        sections.append(f"When exploring {title.lower()}, it's essential to grasp the core principles that drive success in the {niche.lower()} sector. " + 
                       f"Key elements include {', '.join(context.get('terms', [])[:3])} and understanding how these factors interconnect.")
        sections.append("")
        
        # Section 2: Best Practices
        sections.append("## Best Practices and Strategies")
        sections.append(f"Implementing effective strategies in {niche.lower()} requires a systematic approach. Consider these proven methodologies:")
        sections.append("")
        
        practices = [
            f"**Strategic Planning**: Develop a comprehensive approach to {title.lower()}",
            f"**Market Analysis**: Stay informed about current {niche.lower()} trends",
            f"**Performance Optimization**: Continuously improve your {niche.lower()} outcomes",
            f"**Risk Management**: Identify and mitigate potential challenges"
        ]
        
        for practice in practices[:3]:
            sections.append(f"- {practice}")
        sections.append("")
        
        # Section 3: Advanced Techniques
        sections.append("## Advanced Techniques and Insights")
        sections.append(f"For those looking to excel in {niche.lower()}, advanced techniques can provide a competitive edge. " +
                       f"Focus on {random.choice(context.get('phrases', ['industry innovation']))} and continuous improvement.")
        
        return "\n".join(sections)

    def generate_conclusion(self, title: str, niche: str) -> str:
        conclusions = [
            f"## Conclusion\n\nMastering {title.lower()} is essential for success in today's {niche.lower()} environment. By implementing the strategies and insights discussed in this guide, you'll be well-positioned to achieve your goals and stay ahead of the competition.",
            f"## Key Takeaways\n\nAs the {niche.lower()} industry continues to evolve, staying informed about {title.lower()} will remain crucial. Remember to focus on continuous learning, strategic implementation, and adapting to changing market conditions.",
            f"## Final Thoughts\n\nThe journey to mastering {title.lower()} in {niche.lower()} requires dedication and strategic thinking. Use this knowledge as a foundation for your continued growth and success."
        ]
        return random.choice(conclusions)

    def generate_call_to_action(self, niche: str) -> str:
        ctas = [
            f"Ready to take your {niche.lower()} expertise to the next level? Start implementing these strategies today and see the difference they can make in your professional journey.",
            f"What's your experience with these {niche.lower()} concepts? Share your thoughts and questions in the comments below – we'd love to hear from you!",
            f"For more insights and updates on {niche.lower()} trends, subscribe to our newsletter and stay ahead of the curve."
        ]
        return random.choice(ctas)

    def generate_product_hook(self, title: str, niche: str) -> str:
        hooks = [
            f"Transform your {niche.lower()} experience with {title} – the solution professionals trust for exceptional results.",
            f"Discover why {title} is the preferred choice for {niche.lower()} experts worldwide.",
            f"Elevate your {niche.lower()} performance with {title} – designed for those who demand excellence."
        ]
        return random.choice(hooks)

    def generate_feature_list(self, context: Dict[str, List[str]], keywords: List[str]) -> str:
        features = []
        terms = context.get('terms', ['quality', 'performance', 'reliability'])
        
        for i, term in enumerate(terms[:4]):
            features.append(f"- **Enhanced {term.title()}**: Advanced capabilities for superior performance")
        
        if keywords:
            features.append(f"- **Optimized for {keywords[0].title()}**: Specifically designed with your needs in mind")
        
        return "\n".join(features)

    def generate_benefits_list(self, niche: str, context: Dict[str, List[str]]) -> str:
        benefits = [
            f"- Increased efficiency in your {niche.lower()} operations",
            f"- Enhanced performance and reliability",
            f"- Streamlined workflow and improved productivity",
            f"- Professional-grade results you can trust"
        ]
        return "\n".join(benefits)

    def generate_product_differentiators(self, niche: str, context: Dict[str, List[str]]) -> str:
        differentiators = [
            f"Our solution stands out in the {niche.lower()} market through innovative design, proven performance, and exceptional customer support.",
            f"With years of {niche.lower()} expertise behind our development, we understand what professionals need to succeed.",
            f"Join thousands of satisfied customers who have transformed their {niche.lower()} operations with our trusted solution."
        ]
        return random.choice(differentiators)

    def generate_product_cta(self) -> str:
        ctas = [
            "**Ready to experience the difference?** Order now and transform your results today!",
            "**Don't wait – upgrade your performance today!** Contact us for pricing and availability.",
            "**Take action now** and join the professionals who trust our solution for their success."
        ]
        return random.choice(ctas)

    def generate_social_content_by_format(self, format_type: str, title: str, niche: str, context: Dict[str, List[str]], keywords: List[str]) -> str:
        if format_type == 'tip':
            return f"💡 Pro Tip for {niche} professionals:\n\n{title} can significantly impact your success. Here's what you need to know...\n\n{random.choice(context.get('phrases', ['Key insight']))}: Focus on continuous improvement and strategic implementation.\n\n#{niche.replace(' ', '')} #ProTip #Success"
        
        elif format_type == 'question':
            return f"🤔 Question for the {niche} community:\n\nWhat's your experience with {title.lower()}? \n\nIn my experience, the key factors include {', '.join(context.get('terms', [])[:2])}.\n\nShare your thoughts below! 👇\n\n#{niche.replace(' ', '')} #Community #Discussion"
        
        elif format_type == 'fact':
            return f"📊 Did you know?\n\n{title} plays a crucial role in {niche.lower()} success. Professionals who master this concept often see significant improvements in their results.\n\nKey takeaway: {random.choice(context.get('phrases', ['Strategic planning is essential']))}\n\n#{niche.replace(' ', '')} #Facts #Professional"
        
        elif format_type == 'inspiration':
            return f"🚀 Motivation Monday:\n\n\"Success in {niche.lower()} comes from understanding {title.lower()} and taking consistent action.\"\n\nWhat's one step you're taking today to improve your {niche.lower()} game?\n\n#{niche.replace(' ', '')} #Motivation #Success #Growth"
        
        else:  # behind_scenes
            return f"🎯 Behind the scenes:\n\nWorking on {title.lower()} strategies for our {niche.lower()} clients. The key insight? {random.choice(context.get('phrases', ['Innovation drives success']))}\n\nExcited to share the results soon!\n\n#{niche.replace(' ', '')} #BehindTheScenes #Work"

    def generate_youtube_hook(self, title: str, niche: str) -> str:
        hooks = [
            f"If you're struggling with {title.lower()} in {niche.lower()}, this video will change everything for you.",
            f"The one thing about {title.lower()} that most {niche.lower()} professionals get wrong...",
            f"I'm about to reveal the {title.lower()} strategy that transformed my {niche.lower()} results."
        ]
        return random.choice(hooks)

    def generate_youtube_intro(self, title: str, niche: str) -> str:
        return f"Welcome back to the channel! Today we're diving deep into {title.lower()} and how it can revolutionize your {niche.lower()} approach. By the end of this video, you'll have a clear roadmap for implementation."

    def generate_youtube_main_content(self, title: str, niche: str, context: Dict[str, List[str]], keywords: List[str]) -> str:
        sections = [
            "### Point 1: Foundation",
            f"Let's start with the basics of {title.lower()}. In {niche.lower()}, understanding {random.choice(context.get('terms', ['fundamentals']))} is crucial.",
            "",
            "### Point 2: Implementation", 
            f"Now, here's how you actually implement this in your {niche.lower()} workflow. The key is {random.choice(context.get('phrases', ['systematic approach']))}.",
            "",
            "### Point 3: Advanced Strategy",
            f"For those ready to take it to the next level, this advanced technique will set you apart in the {niche.lower()} space."
        ]
        return "\n".join(sections)

    def generate_youtube_cta(self, niche: str) -> str:
        return f"If this helped you understand {niche.lower()} better, smash that like button and subscribe for more content like this. What topic should I cover next? Let me know in the comments below!"

    def generate_youtube_description(self, title: str, niche: str, keywords: List[str]) -> str:
        return f"In this video, we explore {title.lower()} and its impact on {niche.lower()} success. Perfect for professionals looking to enhance their expertise.\n\nKey topics covered:\n- {title} fundamentals\n- Implementation strategies\n- Advanced techniques\n\nKeywords: {', '.join(keywords) if keywords else f'{niche.lower()}, professional development'}"

    def generate_email_subject(self, title: str, niche: str) -> str:
        subjects = [
            f"Your {niche} Update: {title} Insights Inside",
            f"This Week in {niche}: {title} Strategies",
            f"{title} - Your Weekly {niche} Newsletter"
        ]
        return random.choice(subjects)

    def generate_email_greeting(self) -> str:
        greetings = [
            "Hello there!",
            "Hope you're having a great week!",
            "Welcome to this week's update!"
        ]
        return random.choice(greetings)

    def generate_email_main_content(self, title: str, niche: str, context: Dict[str, List[str]], keywords: List[str]) -> str:
        return f"This week, we're focusing on {title.lower()} and its significance in the {niche.lower()} industry. Our team has been analyzing the latest trends and we're excited to share these insights with you."

    def generate_email_sections(self, niche: str, context: Dict[str, List[str]]) -> str:
        sections = [
            "## 📈 This Week's Highlights",
            f"Key developments in {niche.lower()} that caught our attention:",
            f"- New strategies emerging in {random.choice(context.get('terms', ['the industry']))}",
            f"- Market insights on {random.choice(context.get('phrases', ['industry trends']))}",
            "",
            "## 💡 Quick Tip",
            f"Remember: {random.choice(context.get('phrases', ['Consistency is key']))} in {niche.lower()}. Small, consistent actions lead to significant results."
        ]
        return "\n".join(sections)

    def generate_email_closing(self, niche: str) -> str:
        return f"That's all for this week! Keep pushing forward in your {niche.lower()} journey.\n\nBest regards,\nThe Team\n\nP.S. Reply and let us know what {niche.lower()} topics you'd like us to cover next!"

    def generate_generic_content(self, params: Dict[str, Any]) -> str:
        """Generate generic content when specific type is not recognized"""
        title = params.get('title', 'Professional Insights')
        niche = params.get('niche', 'Business')
        
        return self.generate_blog_post(params)

def main():
    """Main function to handle command line arguments"""
    if len(sys.argv) != 2:
        print(json.dumps({"error": "Usage: python content_generator.py '<json_params>'"}))
        sys.exit(1)
    
    try:
        params = json.loads(sys.argv[1])
        generator = ContentGenerator()
        content = generator.generate_content(params)
        
        result = {
            "content": content,
            "word_count": len(content.split()),
            "generated_at": datetime.now().isoformat()
        }
        
        print(json.dumps(result))
        
    except json.JSONDecodeError:
        print(json.dumps({"error": "Invalid JSON parameters"}))
        sys.exit(1)
    except Exception as e:
        print(json.dumps({"error": f"Content generation failed: {str(e)}"}))
        sys.exit(1)

if __name__ == "__main__":
    main()