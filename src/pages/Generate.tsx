import React, { useState, useEffect } from 'react';
import { useDispatch, useSelector } from 'react-redux';
import { RootState, AppDispatch } from '../store';
import { generateContent } from '../store/slices/contentSlice';
import { Wand2, FileText, Users, Video, Mail, Image, Target, Tag, Zap } from 'lucide-react';
import axios from 'axios';
import { fetchUser } from '../store/slices/authSlice';

interface ContentType {
  name: string;
  description: string;
  icon: React.ReactNode;
}

interface Niche {
  name: string;
  description: string;
  keywords: string[];
}

const Generate: React.FC = () => {
  const dispatch = useDispatch<AppDispatch>();
  const { isLoading, generatedContent, error } = useSelector((state: RootState) => state.content);
  const { user } = useSelector((state: RootState) => state.auth);

  const [selectedType, setSelectedType] = useState('');
  const [selectedNiche, setSelectedNiche] = useState('');
  const [title, setTitle] = useState('');
  const [keywords, setKeywords] = useState('');
  const [contentTypes, setContentTypes] = useState<ContentType[]>([]);
  const [niches, setNiches] = useState<Niche[]>([]);

  const contentTypeIcons: { [key: string]: React.ReactNode } = {
    'Blog Post': <FileText className="h-6 w-6" />,
    'Product Description': <Image className="h-6 w-6" />,
    'Social Media Post': <Users className="h-6 w-6" />,
    'YouTube Script': <Video className="h-6 w-6" />,
    'Email Newsletter': <Mail className="h-6 w-6" />
  };

  useEffect(() => {
    const fetchData = async () => {
      try {
        const [typesResponse, nichesResponse] = await Promise.all([
          axios.get('http://localhost:3001/api/content/types', {
            headers: { Authorization: `Bearer ${localStorage.getItem('token')}` }
          }),
          axios.get('http://localhost:3001/api/content/niches', {
            headers: { Authorization: `Bearer ${localStorage.getItem('token')}` }
          })
        ]);

        // Debug: log the API response structure
        console.log('Types response:', typesResponse.data);

        const types = typesResponse.data.types || typesResponse.data || [];
        const typesWithIcons = Array.isArray(types)
          ? types.map((type: any) => ({
              ...type,
              icon: contentTypeIcons[type.name] || <FileText className="h-6 w-6" />
            }))
          : [];

        setContentTypes(typesWithIcons);
        setNiches(nichesResponse.data.niches || []);
      } catch (error) {
        console.error('Error fetching data:', error);
      }
    };

    fetchData();
  }, []);

  useEffect(() => {
    // Fetch user data if we have a token but no user
    const token = localStorage.getItem('token');
    if (token && !user) {
      dispatch(fetchUser());
    }
  }, [dispatch, user]);

  const handleGenerate = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!selectedType || !selectedNiche || !title) return;

    const keywordArray = keywords.split(',').map(k => k.trim()).filter(k => k);

    try {
      await dispatch(generateContent({
        type: selectedType,
        niche: selectedNiche,
        title,
        keywords: keywordArray
      })).unwrap();
    } catch (error) {
      console.error('Generation failed:', error);
    }
  };

  const canGenerate = 
    !!user || // Allow if user exists
    process.env.NODE_ENV === 'development'; // Always allow in development

  // Add this before the return statement
  console.log({
    buttonConditions: {
      selectedType: !!selectedType,
      selectedNiche: !!selectedNiche,
      hasTitle: !!title,
      isLoading,
      canGenerate,
      user: !!user,
      usageCount: user?.usage_count,
      usageLimit: user?.usage_limit
    }
  });

  useEffect(() => {
    console.log('Auth State:', {
      user,
      token: localStorage.getItem('token'),
      isAuthenticated: !!user,
      subscriptionTier: user?.subscription_tier,
      usageCount: user?.usage_count,
      usageLimit: user?.usage_limit
    });
  }, [user]);

  return (
    <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
      <div className="mb-8">
        <h1 className="text-3xl font-bold text-gray-900 mb-2">Generate Content</h1>
        <p className="text-gray-600">
          Create high-quality, AI-powered content tailored to your niche and audience.
        </p>
      </div>

      {/* Usage Warning */}
      {!canGenerate && (
        <div className="bg-yellow-50 border border-yellow-200 rounded-lg p-4 mb-6">
          <div className="flex items-center">
            <Zap className="h-5 w-5 text-yellow-600 mr-2" />
            <p className="text-yellow-800">
              You've reached your monthly limit. <a href="/pricing" className="font-medium underline">Upgrade your plan</a> to continue generating content.
            </p>
          </div>
        </div>
      )}

      <div className="grid lg:grid-cols-2 gap-8">
        {/* Generation Form */}
        <div className="bg-white rounded-lg shadow-sm border border-gray-200 p-6">
          <h2 className="text-xl font-semibold text-gray-900 mb-6">Content Configuration</h2>

          <form onSubmit={handleGenerate} className="space-y-6">
            {/* Content Type Selection */}
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-3">
                <FileText className="h-4 w-4 inline mr-2" />
                Content Type
              </label>
              <div className="grid grid-cols-1 gap-3">
                {contentTypes.map((type) => (
                  <div
                    key={type.name}
                    className={`relative cursor-pointer border rounded-lg p-4 transition-all ${
                      selectedType === type.name
                        ? 'border-blue-500 bg-blue-50'
                        : 'border-gray-200 hover:border-gray-300'
                    }`}
                    onClick={() => setSelectedType(type.name)}
                  >
                    <div className="flex items-center">
                      <div className={`mr-3 ${selectedType === type.name ? 'text-blue-600' : 'text-gray-400'}`}>
                        {type.icon}
                      </div>
                      <div>
                        <h3 className="font-medium text-gray-900">{type.name}</h3>
                        <p className="text-sm text-gray-600">{type.description}</p>
                      </div>
                    </div>
                    {selectedType === type.name && (
                      <div className="absolute top-2 right-2">
                        <div className="w-4 h-4 bg-blue-600 rounded-full flex items-center justify-center">
                          <div className="w-2 h-2 bg-white rounded-full"></div>
                        </div>
                      </div>
                    )}
                  </div>
                ))}
              </div>
            </div>

            {/* Niche Selection */}
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-3">
                <Target className="h-4 w-4 inline mr-2" />
                Target Niche
              </label>
              <select
                value={selectedNiche}
                onChange={(e) => setSelectedNiche(e.target.value)}
                className="w-full px-3 py-3 border border-gray-300 rounded-md shadow-sm focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-blue-500"
              >
                <option value="">Select a niche...</option>
                {niches.map((niche) => (
                  <option key={niche.name} value={niche.name}>
                    {niche.name}
                  </option>
                ))}
              </select>
              {selectedNiche && (
                <p className="mt-2 text-sm text-gray-600">
                  {niches.find(n => n.name === selectedNiche)?.description}
                </p>
              )}
            </div>

            {/* Title Input */}
            <div>
              <label htmlFor="title" className="block text-sm font-medium text-gray-700 mb-2">
                Content Title
              </label>
              <input
                type="text"
                id="title"
                value={title}
                onChange={(e) => setTitle(e.target.value)}
                className="w-full px-3 py-3 border border-gray-300 rounded-md shadow-sm focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-blue-500"
                placeholder="Enter your content title..."
              />
            </div>

            {/* Keywords Input */}
            <div>
              <label htmlFor="keywords" className="block text-sm font-medium text-gray-700 mb-2">
                <Tag className="h-4 w-4 inline mr-2" />
                Keywords (comma-separated)
              </label>
              <input
                type="text"
                id="keywords"
                value={keywords}
                onChange={(e) => setKeywords(e.target.value)}
                className="w-full px-3 py-3 border border-gray-300 rounded-md shadow-sm focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-blue-500"
                placeholder="SEO, marketing, growth..."
              />
              <p className="mt-1 text-sm text-gray-500">
                Add relevant keywords to optimize your content for search engines
              </p>
            </div>

            {/* Generate Button */}
            <button
              type="submit"
              disabled={!selectedType || !selectedNiche || !title || !canGenerate} // removed isLoading
              className="w-full bg-blue-600 text-white py-3 px-4 rounded-md font-semibold hover:bg-blue-700 
              focus:outline-none focus:ring-2 focus:ring-blue-500 focus:ring-offset-2 
              disabled:opacity-50 disabled:cursor-not-allowed transition-colors flex items-center justify-center"
            >
              {isLoading ? (
                <>
                  <div className="animate-spin rounded-full h-5 w-5 border-b-2 border-white mr-2"></div>
                  Generating...
                </>
              ) : (
                <>
                  <Wand2 className="h-5 w-5 mr-2" />
                  Generate Content
                </>
              )}
            </button>
          </form>
        </div>

        {/* Generated Content Display */}
        <div className="bg-white rounded-lg shadow-sm border border-gray-200">
          <div className="p-6 border-b border-gray-200">
            <h2 className="text-xl font-semibold text-gray-900">Generated Content</h2>
          </div>

          <div className="p-6">
            {error && (
              <div className="bg-red-50 border border-red-200 text-red-700 px-4 py-3 rounded-md mb-4">
                {error}
              </div>
            )}

            {generatedContent ? (
              <div>
                <div className="flex items-center justify-between mb-4">
                  <span className="text-sm text-gray-600">
                    Word count: {generatedContent.split(/\s+/).length}
                  </span>
                  <button
                    onClick={() => navigator.clipboard.writeText(generatedContent)}
                    className="text-blue-600 hover:text-blue-500 text-sm font-medium"
                  >
                    Copy to clipboard
                  </button>
                </div>
                <div className="prose max-w-none">
                  <div className="whitespace-pre-wrap text-gray-800 leading-relaxed">
                    {generatedContent}
                  </div>
                </div>
              </div>
            ) : (
              <div className="text-center py-12">
                <Wand2 className="h-12 w-12 text-gray-400 mx-auto mb-4" />
                <h3 className="text-lg font-medium text-gray-900 mb-2">Ready to create content?</h3>
                <p className="text-gray-600">
                  Fill out the form and click generate to create your AI-powered content.
                </p>
              </div>
            )}
          </div>
        </div>
      </div>

      {/* Tips Section */}
      <div className="mt-8 bg-blue-50 rounded-lg p-6">
        <h3 className="text-lg font-semibold text-blue-900 mb-4">Tips for Better Content</h3>
        <div className="grid md:grid-cols-2 gap-4 text-sm text-blue-800">
          <div>
            <h4 className="font-medium mb-2">Title Best Practices:</h4>
            <ul className="space-y-1">
              <li>• Be specific and descriptive</li>
              <li>• Include your main keyword</li>
              <li>• Keep it under 60 characters for SEO</li>
            </ul>
          </div>
          <div>
            <h4 className="font-medium mb-2">Keyword Strategy:</h4>
            <ul className="space-y-1">
              <li>• Use 3-5 relevant keywords</li>
              <li>• Include long-tail keywords</li>
              <li>• Focus on search intent</li>
            </ul>
          </div>
        </div>
      </div>
    </div>
  );
};

export default Generate;