import { createSlice, createAsyncThunk } from '@reduxjs/toolkit';
import axios from 'axios';

// Add base URL constant
const BASE_URL = 'http://localhost:3001';

interface Content {
  id: string;
  title: string;
  content: string;
  type: string;
  niche: string;
  created_at: string;
}

interface ContentState {
  contents: Content[];
  isLoading: boolean;
  error: string | null;
  generatedContent: string | null;
}

const initialState: ContentState = {
  contents: [],
  isLoading: false,
  error: null,
  generatedContent: null,
};

// Generate content
export const generateContent = createAsyncThunk(
  'content/generate',
  async (params: { type: string; niche: string; title: string; keywords: string[] }) => {
    const response = await axios.post(`${BASE_URL}/api/content/generate`, params, {
      headers: {
        Authorization: `Bearer ${localStorage.getItem('token')}`
      }
    });
    return response.data;
  }
);

// Fetch all contents
export const fetchContents = createAsyncThunk(
  'content/fetchAll',
  async () => {
    const response = await axios.get(`${BASE_URL}/api/content`, {
      headers: {
        Authorization: `Bearer ${localStorage.getItem('token')}`
      }
    });
    return response.data;
  }
);

// Delete content
export const deleteContent = createAsyncThunk(
  'content/delete',
  async (id: string) => {
    await axios.delete(`${BASE_URL}/api/content/${id}`, {
      headers: {
        Authorization: `Bearer ${localStorage.getItem('token')}`
      }
    });
    return id;
  }
);

const contentSlice = createSlice({
  name: 'content',
  initialState,
  reducers: {
    clearGeneratedContent: (state) => {
      state.generatedContent = null;
    },
  },
  extraReducers: (builder) => {
    builder
      .addCase(generateContent.pending, (state) => {
        state.isLoading = true;
        state.error = null;
      })
      .addCase(generateContent.fulfilled, (state, action) => {
        state.isLoading = false;
        state.generatedContent = action.payload.content;
        state.contents.unshift(action.payload);
      })
      .addCase(generateContent.rejected, (state, action) => {
        state.isLoading = false;
        state.error = action.error.message || 'Content generation failed';
      })
      .addCase(fetchContents.pending, (state) => {
        state.isLoading = true;
        state.error = null;
      })
      .addCase(fetchContents.fulfilled, (state, action) => {
        // Handles both raw array or { contents: [] }
        state.isLoading = false;
        state.contents = Array.isArray(action.payload)
          ? action.payload
          : action.payload.contents || [];
      })
      .addCase(fetchContents.rejected, (state, action) => {
        state.isLoading = false;
        state.error = action.error.message || 'Failed to fetch content';
      })
      .addCase(deleteContent.fulfilled, (state, action) => {
        state.contents = state.contents.filter(c => c.id !== action.payload);
      });
  },
});

export const { clearGeneratedContent } = contentSlice.actions;
export default contentSlice.reducer;
