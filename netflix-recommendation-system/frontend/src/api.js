import axios from 'axios';

const API_BASE_URL = 'http://localhost:5001';

export const fetchMovies = async () => {
    try {
        const response = await axios.get(`${API_BASE_URL}/movies`);
        return response.data.movies;
    } catch (error) {
        console.error('Error fetching movies:', error);
        return [];
    }
};

export const getRecommendations = async (movieTitle) => {
    try {
        const response = await axios.get(`${API_BASE_URL}/recommend/${encodeURIComponent(movieTitle)}`);
        return response.data.movies;
    } catch (error) {
        console.error('Error getting recommendations:', error);
        return [];
    }
};

export const fetchTrending = async () => {
    try {
        const response = await axios.get(`${API_BASE_URL}/trending`);
        return response.data.movies;
    } catch (error) {
        console.error('Error fetching trending movies:', error);
        return [];
    }
};

export const searchMovies = async (query) => {
    try {
        const response = await axios.get(`${API_BASE_URL}/search?query=${encodeURIComponent(query)}`);
        return response.data.movies;
    } catch (error) {
        console.error('Error searching movies:', error);
        return [];
    }
};

export const getTrailer = async (movieTitle, movieId = null) => {
    try {
        const url = movieId
            ? `${API_BASE_URL}/trailer/${encodeURIComponent(movieTitle)}?id=${movieId}`
            : `${API_BASE_URL}/trailer/${encodeURIComponent(movieTitle)}`;
        const response = await axios.get(url);
        return response.data;
    } catch (error) {
        console.error('Error fetching trailer:', error);
        // Graceful fallback — open YouTube search directly
        return {
            found: false,
            fallback_url: `https://www.youtube.com/results?search_query=${encodeURIComponent(movieTitle + ' official trailer')}`
        };
    }
};
