import React, { useEffect, useState } from 'react';
import { useDispatch, useSelector } from 'react-redux';
import { RootState, AppDispatch } from '../store';
import { fetchPlans, upgradePlan } from '../store/slices/subscriptionSlice';
import { Check, Zap, Crown, Rocket } from 'lucide-react';

const Pricing: React.FC = () => {
  const dispatch = useDispatch<AppDispatch>();
  const { plans, isLoading } = useSelector((state: RootState) => state.subscription);
  const { user } = useSelector((state: RootState) => state.auth);
  const [selectedPlan, setSelectedPlan] = useState<string | null>(null);

  useEffect(() => {
    dispatch(fetchPlans());
  }, [dispatch]);

  const handleUpgrade = async (planId: string) => {
    if (!user) return;
    
    setSelectedPlan(planId);
    try {
      await dispatch(upgradePlan(planId)).unwrap();
      // In a real app, this would handle payment processing
      alert('Plan upgraded successfully! (In production, this would integrate with a payment processor)');
    } catch (error) {
      console.error('Upgrade failed:', error);
      alert('Upgrade failed. Please try again.');
    } finally {
      setSelectedPlan(null);
    }
  };

  const getPlanIcon = (planName: string) => {
    switch (planName.toLowerCase()) {
      case 'free':
        return <Zap className="h-8 w-8 text-gray-600" />;
      case 'pro':
        return <Crown className="h-8 w-8 text-blue-600" />;
      case 'business':
        return <Rocket className="h-8 w-8 text-purple-600" />;
      default:
        return <Zap className="h-8 w-8 text-gray-600" />;
    }
  };

  const getPlanColor = (planName: string) => {
    switch (planName.toLowerCase()) {
      case 'free':
        return 'border-gray-200 bg-white';
      case 'pro':
        return 'border-blue-500 bg-blue-50 ring-2 ring-blue-500';
      case 'business':
        return 'border-purple-200 bg-white';
      default:
        return 'border-gray-200 bg-white';
    }
  };

  const getButtonStyle = (planName: string) => {
    switch (planName.toLowerCase()) {
      case 'free':
        return 'bg-gray-100 text-gray-900 hover:bg-gray-200';
      case 'pro':
        return 'bg-blue-600 text-white hover:bg-blue-700';
      case 'business':
        return 'bg-purple-600 text-white hover:bg-purple-700';
      default:
        return 'bg-gray-100 text-gray-900 hover:bg-gray-200';
    }
  };

  if (isLoading) {
    return (
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        <div className="flex items-center justify-center py-12">
          <div className="animate-spin rounded-full h-8 w-8 border-b-2 border-blue-600"></div>
        </div>
      </div>
    );
  }

  return (
    <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
      {/* Header */}
      <div className="text-center mb-12">
        <h1 className="text-4xl font-bold text-gray-900 mb-4">
          Choose Your Plan
        </h1>
        <p className="text-xl text-gray-600 max-w-3xl mx-auto">
          Select the perfect plan for your content creation needs. Upgrade or downgrade at any time.
        </p>
        {user && (
          <div className="mt-4 inline-flex items-center px-4 py-2 bg-blue-100 text-blue-800 rounded-full">
            <Crown className="h-4 w-4 mr-2" />
            Current plan: <span className="font-semibold ml-1 capitalize">{user.subscription_tier}</span>
          </div>
        )}
      </div>

      {/* Pricing Grid */}
      <div className="grid md:grid-cols-3 gap-8 max-w-6xl mx-auto">
        {(plans || []).map((plan) => (
          <div
            key={plan.id}
            className={`relative rounded-lg p-8 ${getPlanColor(plan.name)} transition-all duration-200 hover:shadow-lg`}
          >
            {plan.name.toLowerCase() === 'pro' && (
              <div className="absolute -top-4 left-1/2 transform -translate-x-1/2">
                <span className="bg-blue-600 text-white px-4 py-1 rounded-full text-sm font-semibold">
                  Most Popular
                </span>
              </div>
            )}

            <div className="text-center mb-8">
              <div className="flex justify-center mb-4">
                {getPlanIcon(plan.name)}
              </div>
              <h3 className="text-2xl font-bold text-gray-900 mb-2">{plan.name}</h3>
              <div className="mb-4">
                <span className="text-4xl font-bold text-gray-900">${plan.price}</span>
                <span className="text-gray-600">/month</span>
              </div>
              <p className="text-gray-600">
                {plan.limit === 0 ? 'Unlimited' : plan.limit} content pieces per month
              </p>
            </div>

            <ul className="space-y-4 mb-8">
              {plan.features.map((feature, index) => (
                <li key={index} className="flex items-start">
                  <Check className="h-5 w-5 text-green-500 mr-3 mt-0.5 flex-shrink-0" />
                  <span className="text-gray-700">{feature}</span>
                </li>
              ))}
            </ul>

            <button
              onClick={() => handleUpgrade(plan.id)}
              disabled={
                selectedPlan === plan.id ||
                (user && user.subscription_tier === plan.name.toLowerCase())
              }
              className={`w-full py-3 px-4 rounded-md font-semibold transition-colors ${getButtonStyle(plan.name)} ${
                user && user.subscription_tier === plan.name.toLowerCase()
                  ? 'opacity-50 cursor-not-allowed'
                  : ''
              }`}
            >
              {selectedPlan === plan.id ? (
                <div className="flex items-center justify-center">
                  <div className="animate-spin rounded-full h-4 w-4 border-b-2 border-current mr-2"></div>
                  Processing...
                </div>
              ) : user && user.subscription_tier === plan.name.toLowerCase() ? (
                'Current Plan'
              ) : plan.price === 0 ? (
                'Get Started'
              ) : (
                `Upgrade to ${plan.name}`
              )}
            </button>
          </div>
        ))}
      </div>

      {/* FAQ Section */}
      <div className="mt-16 max-w-4xl mx-auto">
        <h2 className="text-2xl font-bold text-gray-900 text-center mb-8">
          Frequently Asked Questions
        </h2>
        <div className="space-y-8">
          <div>
            <h3 className="text-lg font-semibold text-gray-900 mb-2">
              Can I change my plan at any time?
            </h3>
            <p className="text-gray-600">
              Yes, you can upgrade or downgrade your plan at any time. Changes will be reflected in your next billing cycle.
            </p>
          </div>

          <div>
            <h3 className="text-lg font-semibold text-gray-900 mb-2">
              What happens if I exceed my monthly limit?
            </h3>
            <p className="text-gray-600">
              If you reach your monthly content generation limit, you'll need to wait until the next billing cycle or upgrade to a higher plan to continue generating content.
            </p>
          </div>

          <div>
            <h3 className="text-lg font-semibold text-gray-900 mb-2">
              Is there a free trial?
            </h3>
            <p className="text-gray-600">
              Yes! Our Free plan gives you 50 content pieces per month forever. You can upgrade to paid plans when you need more capacity.
            </p>
          </div>

          <div>
            <h3 className="text-lg font-semibold text-gray-900 mb-2">
              What payment methods do you accept?
            </h3>
            <p className="text-gray-600">
              We accept all major credit cards, PayPal, and bank transfers for annual plans. All payments are processed securely.
            </p>
          </div>
        </div>
      </div>

      {/* CTA Section */}
      <div className="mt-16 bg-blue-50 rounded-lg p-8 text-center">
        <h2 className="text-2xl font-bold text-gray-900 mb-4">
          Need a Custom Solution?
        </h2>
        <p className="text-gray-600 mb-6">
          Looking for enterprise features, custom integrations, or higher limits? 
          Let's talk about a custom plan that fits your needs.
        </p>
        <button className="bg-blue-600 text-white px-6 py-3 rounded-md font-semibold hover:bg-blue-700 transition-colors">
          Contact Sales
        </button>
      </div>
    </div>
  );
};

export default Pricing;