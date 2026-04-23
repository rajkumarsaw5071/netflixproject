from flask import Flask, request, jsonify
from flask_cors import CORS
from recommender import Recommender
import os
import requests
import time
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
CORS(app)

recommender = Recommender()

# TMDB API Key (You can get one for free at https://www.themoviedb.org/documentation/api)
TMDB_API_KEY = os.getenv("TMDB_API_KEY", "8265bd1679663a7ea12ac168da84d2e8")

# Session for more resilient requests
session = requests.Session()
session.headers.update({
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
})

# Hardcoded mapping for critical movies to bypass TMDB issues
TRAILER_MAP = {
    27205: "YoHD9XB024k",   # Inception
    19995: "5PSNL1qE6VY",   # Avatar
    157336: "zSWdZVtqx7E",  # Interstellar
    155: "EXeTwQWrcwY",     # The Dark Knight
    13: "6hB3S9bIaco",      # Forrest Gump
    680: "s7EdQ4FqbhY",     # Pulp Fiction
}

def get_movie_poster(movie_title, movie_id=None):
    try:
        # If we have an ID, we can get the movie details directly
        if not movie_id:
            id_to_use = get_tmdb_movie_id(movie_title)
        else:
            id_to_use = movie_id

        if id_to_use:
            url = f"https://api.themoviedb.org/3/movie/{id_to_use}?api_key={TMDB_API_KEY}"
            response = session.get(url, timeout=10)
            if response.status_code == 200:
                data = response.json()
                if 'poster_path' in data:
                    return f"https://image.tmdb.org/t/p/w500{data['poster_path']}"
        
        # Fallback to search
        url = f"https://api.themoviedb.org/3/search/movie?api_key={TMDB_API_KEY}&query={movie_title}"
        response = session.get(url, timeout=10)
        if response.status_code == 200:
            data = response.json()
            if data.get('results'):
                poster_path = data['results'][0]['poster_path']
                return f"https://image.tmdb.org/t/p/w500{poster_path}"
        return "https://via.placeholder.com/500x750?text=No+Poster"
    except Exception as e:
        print(f"Error fetching poster: {e}")
        return "https://via.placeholder.com/500x750?text=No+Poster"

def get_tmdb_movie_id(movie_title):
    """Search TMDB for a movie and return its numeric ID."""
    try:
        url = f"https://api.themoviedb.org/3/search/movie?api_key={TMDB_API_KEY}&query={movie_title}&language=en-US&page=1"
        response = session.get(url, timeout=10)
        if response.status_code == 200:
            data = response.json()
            if data.get('results'):
                return data['results'][0]['id']
    except Exception as e:
        print(f"Error getting movie ID: {e}")
    return None

@app.route('/movies', methods=['GET'])
def get_movies():
    try:
        movies_df = recommender.load_data()
        movie_list = movies_df['title'].tolist()
        return jsonify({"movies": movie_list})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/recommend/<movie_name>', methods=['GET'])
def recommend_movies(movie_name):
    try:
        # Get content-based recommendations
        content_based = recommender.recommend(movie_name)
        # Get collaborative recommendations
        collaborative = recommender.collaborative_recommend(movie_name)
        
        # Merge and deduplicate by ID
        merged = []
        seen_ids = set()
        for m in content_based + collaborative:
            if m['id'] not in seen_ids:
                merged.append(m)
                seen_ids.add(m['id'])
        
        recommendations = []
        for movie in merged[:10]:
            poster = get_movie_poster(movie['title'], movie['id'])
            recommendations.append({
                "id": movie['id'],
                "title": movie['title'],
                "poster": poster
            })
        return jsonify({"movies": recommendations})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/trending', methods=['GET'])
def get_trending():
    """Fetch weekly trending movies from TMDB."""
    try:
        url = f"https://api.themoviedb.org/3/trending/movie/week?api_key={TMDB_API_KEY}"
        response = session.get(url, timeout=10)
        if response.status_code == 200:
            data = response.json()
            movies = []
            for m in data.get('results', []):
                movies.append({
                    "id": m['id'],
                    "title": m.get('title') or m.get('name'),
                    "poster": f"https://image.tmdb.org/t/p/w500{m.get('poster_path')}" if m.get('poster_path') else None,
                    "rating": m.get('vote_average'),
                    "release_date": m.get('release_date') or m.get('first_air_date'),
                    "backdrop": f"https://image.tmdb.org/t/p/original{m.get('backdrop_path')}" if m.get('backdrop_path') else None,
                    "overview": m.get('overview')
                })
            return jsonify({"movies": movies})
        return jsonify({"error": "Failed to fetch trending movies"}), response.status_code
    except Exception as e:
        print(f"Error fetching trending: {e}")
        # Return empty list instead of 500 to keep UI stable
        return jsonify({"movies": [], "error": "TMDB unreachable", "details": str(e)}), 200

@app.route('/search', methods=['GET'])
def search_movies():
    """Search for movies on TMDB."""
    query = request.args.get('query')
    if not query:
        return jsonify({"movies": []})
    try:
        url = f"https://api.themoviedb.org/3/search/movie?api_key={TMDB_API_KEY}&query={requests.utils.quote(query)}"
        response = session.get(url, timeout=10)
        if response.status_code == 200:
            data = response.json()
            movies = []
            for m in data.get('results', []):
                movies.append({
                    "id": m['id'],
                    "title": m.get('title'),
                    "poster": f"https://image.tmdb.org/t/p/w500{m.get('poster_path')}" if m.get('poster_path') else None,
                    "rating": m.get('vote_average'),
                    "release_date": m.get('release_date'),
                    "backdrop": f"https://image.tmdb.org/t/p/original{m.get('backdrop_path')}" if m.get('backdrop_path') else None,
                    "overview": m.get('overview')
                })
            return jsonify({"movies": movies})
        return jsonify({"error": "Failed to search movies"}), response.status_code
    except Exception as e:
        print(f"Search error: {e}")
        # Return empty list instead of 500 to keep UI stable
        return jsonify({"movies": [], "error": "TMDB unreachable", "details": str(e)}), 200

@app.route('/trailer/<path:movie_name>', methods=['GET'])
def get_trailer(movie_name):
    """Fetch a YouTube trailer key for a movie via TMDB. Falls back to YouTube search."""
    youtube_search_url = f"https://www.youtube.com/results?search_query={requests.utils.quote(movie_name + ' official trailer')}"
    try:
        # Check if movie_id is passed as a query param
        movie_id = request.args.get('id')
        
        if movie_id:
            movie_id = int(movie_id)
            if movie_id in TRAILER_MAP:
                trailer_key = TRAILER_MAP[movie_id]
                return jsonify({
                    "found": True,
                    "trailer_key": trailer_key,
                    "embed_url": f"https://www.youtube.com/embed/{trailer_key}?autoplay=1&rel=0&modestbranding=1"
                })

        if not movie_id:
            movie_id = get_tmdb_movie_id(movie_name)
        
        if not movie_id:
            return jsonify({
                "found": False,
                "fallback_url": youtube_search_url
            })

        # Check mapping again if we just found the ID
        if movie_id in TRAILER_MAP:
            trailer_key = TRAILER_MAP[movie_id]
            return jsonify({
                "found": True,
                "trailer_key": trailer_key,
                "embed_url": f"https://www.youtube.com/embed/{trailer_key}?autoplay=1&rel=0&modestbranding=1"
            })

        videos_url = f"https://api.themoviedb.org/3/movie/{movie_id}/videos?api_key={TMDB_API_KEY}&language=en-US"
        response = session.get(videos_url, timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            trailer_key = None
            # Prefer official trailer, then any trailer, then any YouTube video
            for result in data.get('results', []):
                if result.get('site') == 'YouTube' and result.get('type') == 'Trailer':
                    trailer_key = result['key']
                    break
            if not trailer_key:
                for result in data.get('results', []):
                    if result.get('site') == 'YouTube':
                        trailer_key = result['key']
                        break

            if trailer_key:
                return jsonify({
                    "found": True,
                    "trailer_key": trailer_key,
                    "embed_url": f"https://www.youtube.com/embed/{trailer_key}?autoplay=1&rel=0&modestbranding=1"
                })
        
        return jsonify({
            "found": False,
            "fallback_url": youtube_search_url
        })
    except Exception as e:
        print(f"Error fetching trailer: {e}")
        return jsonify({
            "found": False,
            "fallback_url": youtube_search_url,
            "error_msg": str(e)
        })

if __name__ == '__main__':
    # Ensure models are trained
    if not os.path.exists('model.pkl') or not os.path.exists('similarity.pkl'):
        print("Training models...")
        recommender.train_model()
    
    app.run(debug=True, port=5001)
