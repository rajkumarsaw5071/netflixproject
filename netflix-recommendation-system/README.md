# Netflix Movie Recommendation System

A complete, production-ready movie recommendation system built with Python, Flask, and React. This system uses both Content-Based and Collaborative Filtering techniques to provide accurate and personalized movie suggestions.

![Netflix UI Preview](https://images.unsplash.com/photo-1574267432553-4b4628081c31?ixlib=rb-1.2.1&auto=format&fit=crop&w=1000&q=80)

## 🚀 Features

- **Dual Recommendation Engine**: Implements both Content-Based (tags, genres, cast) and Collaborative Filtering (user ratings).
- **Netflix-Inspired UI**: A premium, responsive design with smooth animations and dark mode.
- **Dynamic Search**: Real-time movie search with auto-suggestions.
- **TMDB Integration**: Automatically fetches movie posters using The Movie Database API.
- **Fast Similarity Calculation**: Uses Cosine Similarity for efficient and relevant results.

## 🛠️ Tech Stack

- **Backend**: Python, Flask, Pandas, Scikit-learn, Pickle
- **Frontend**: React, Vite, Axios, Framer Motion, Lucide React
- **Styling**: Vanilla CSS (Custom Netflix Theme)

## 📋 Prerequisites

- Python 3.8+
- Node.js 16+
- npm

## 🏗️ Project Structure

```text
netflix-recommendation-system/
├── backend/
│   ├── app.py             # Flask API
│   ├── recommender.py     # ML Recommendation Logic
│   ├── model.pkl          # Saved Movie Data
│   ├── similarity.pkl      # Content Similarity Matrix
│   ├── requirements.txt   # Backend Dependencies
│   └── data/              # CSV Datasets
└── frontend/
    ├── src/
    │   ├── components/    # Reusable UI Components
    │   ├── pages/         # Page Templates
    │   ├── api.js         # API Client
    │   └── styles.css      # Core Styling
    └── package.json       # Frontend Dependencies
```

## ⚙️ Setup Instructions

### 1. Backend Setup

```bash
cd backend
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
python3 app.py
```

### 2. Frontend Setup

```bash
cd frontend
npm install
npm run dev
```

The app should now be running at `http://localhost:5173`. Make sure the Flask API is running on `http://localhost:5001`.

## 🧠 Recommendation Logic

- **Content-Based**: We create a "tags" column by merging movie overviews, genres, keywords, cast, and crew. We then use `CountVectorizer` and `cosine_similarity` to find the most similar movies based on these tags.
- **Collaborative**: We use a pivot table of user ratings to calculate movie-movie similarity based on user behavior patterns.

## 🌟 Future Enhancements

- User Authentication and Watchlists.
- Hybrid recommendation scoring.
- Cloud deployment (Heroku/AWS/Vercel).
- Mobile App version.

## 📄 License

MIT License. Feel free to use and modify!
