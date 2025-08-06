import { createSlice, createAsyncThunk } from '@reduxjs/toolkit';
import axios from 'axios';

interface SubscriptionState {
  plans: Array<{
    id: string;
    name: string;
    price: number;
    features: string[];
    limit: number;
  }>;
  isLoading: boolean;
  error: string | null;
}

const initialState: SubscriptionState = {
  plans: [],
  isLoading: false,
  error: null,
};

export const fetchPlans = createAsyncThunk(
  'subscription/fetchPlans',
  async () => {
    const response = await axios.get('/api/subscription/plans');
    return response.data;
  }
);

export const upgradePlan = createAsyncThunk(
  'subscription/upgrade',
  async (planId: string) => {
    const response = await axios.post('/api/subscription/upgrade', { planId });
    return response.data;
  }
);

const subscriptionSlice = createSlice({
  name: 'subscription',
  initialState,
  reducers: {},
  extraReducers: (builder) => {
    builder
      .addCase(fetchPlans.fulfilled, (state, action) => {
        state.plans = action.payload.plans;
      })
      .addCase(upgradePlan.fulfilled, (state, action) => {
        // Handle successful upgrade
      });
  },
});

export default subscriptionSlice.reducer;