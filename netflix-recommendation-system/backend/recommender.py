import pandas as pd
import numpy as np
import ast
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import pickle
import os

class Recommender:
    def __init__(self):
        self.movies = None
        self.similarity = None
        self.data_dir = os.path.join(os.path.dirname(__file__), 'data')

    def load_data(self):
        movies = pd.read_csv(os.path.join(self.data_dir, 'movies.csv'))
        credits = pd.read_csv(os.path.join(self.data_dir, 'credits.csv'))
        keywords = pd.read_csv(os.path.join(self.data_dir, 'keywords.csv'))

        # Merge datasets
        movies = movies.merge(credits, left_on='id', right_on='movie_id', suffixes=('', '_y'))
        movies = movies.merge(keywords, on='id')
        
        # Keep relevant columns
        movies = movies[['id', 'title', 'overview', 'genres', 'keywords', 'cast', 'crew']]
        movies.dropna(inplace=True)
        return movies

    def convert(self, obj):
        L = []
        for i in ast.literal_eval(obj):
            L.append(i['name'])
        return L

    def convert3(self, obj):
        L = []
        counter = 0
        for i in ast.literal_eval(obj):
            if counter != 3:
                L.append(i['name'])
                counter += 1
            else:
                break
        return L

    def fetch_director(self, obj):
        L = []
        for i in ast.literal_eval(obj):
            if i['job'] == 'Director':
                L.append(i['name'])
                break
        return L

    def preprocess(self, movies):
        movies['genres'] = movies['genres'].apply(self.convert)
        movies['keywords'] = movies['keywords'].apply(self.convert)
        movies['cast'] = movies['cast'].apply(self.convert3)
        movies['crew'] = movies['crew'].apply(self.fetch_director)

        movies['overview'] = movies['overview'].apply(lambda x: x.split())
        
        # Remove spaces
        movies['genres'] = movies['genres'].apply(lambda x: [i.replace(" ", "") for i in x])
        movies['keywords'] = movies['keywords'].apply(lambda x: [i.replace(" ", "") for i in x])
        movies['cast'] = movies['cast'].apply(lambda x: [i.replace(" ", "") for i in x])
        movies['crew'] = movies['crew'].apply(lambda x: [i.replace(" ", "") for i in x])

        movies['tags'] = movies['overview'] + movies['genres'] + movies['keywords'] + movies['cast'] + movies['crew']
        
        new_df = movies[['id', 'title', 'tags']]
        new_df['tags'] = new_df['tags'].apply(lambda x: " ".join(x))
        new_df['tags'] = new_df['tags'].apply(lambda x: x.lower())
        
        return new_df

    def train_model(self):
        movies = self.load_data()
        new_df = self.preprocess(movies)
        
        cv = CountVectorizer(max_features=5000, stop_words='english')
        vectors = cv.fit_transform(new_df['tags']).toarray()
        
        self.similarity = cosine_similarity(vectors)
        self.movies = new_df
        
        # Save models
        pickle.dump(new_df, open(os.path.join(os.path.dirname(__file__), 'model.pkl'), 'wb'))
        pickle.dump(self.similarity, open(os.path.join(os.path.dirname(__file__), 'similarity.pkl'), 'wb'))
        print("Content-based models trained and saved successfully.")

    def recommend(self, movie_name):
        try:
            if self.movies is None:
                self.movies = pickle.load(open(os.path.join(os.path.dirname(__file__), 'model.pkl'), 'rb'))
                self.similarity = pickle.load(open(os.path.join(os.path.dirname(__file__), 'similarity.pkl'), 'rb'))

            movie_index = self.movies[self.movies['title'] == movie_name].index[0]
            distances = self.similarity[movie_index]
            movies_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:11]
            
            recommendations = []
            for i in movies_list:
                row = self.movies.iloc[i[0]]
                recommendations.append({
                    "id": int(row.id),
                    "title": row.title
                })
            return recommendations
        except Exception as e:
            print(f"Error in content-based recommendation: {e}")
            return []

    def collaborative_recommend(self, movie_title):
        """
        Simple item-item collaborative filtering based on user ratings.
        """
        try:
            ratings = pd.read_csv(os.path.join(self.data_dir, 'ratings.csv'))
            movies = pd.read_csv(os.path.join(self.data_dir, 'movies.csv'))
            
            # Pivot table: users as rows, movies as columns
            user_ratings = ratings.pivot_table(index='userId', columns='movieId', values='rating').fillna(0)
            
            # Similarity between items
            item_similarity = cosine_similarity(user_ratings.T)
            item_sim_df = pd.DataFrame(item_similarity, index=user_ratings.columns, columns=user_ratings.columns)
            
            # Find movie ID
            movie_id = movies[movies['title'] == movie_title]['id'].values[0]
            
            # Get similar movies
            similar_scores = item_sim_df[movie_id].sort_values(ascending=False)[1:11]
            similar_movie_ids = similar_scores.index.tolist()
            
            recommendations = []
            for _, row in movies[movies['id'].isin(similar_movie_ids)].iterrows():
                recommendations.append({
                    "id": int(row.id),
                    "title": row.title
                })
            return recommendations
        except Exception as e:
            print(f"Error in collaborative recommendation: {e}")
            return []

if __name__ == "__main__":
    recommender = Recommender()
    recommender.train_model()
    print("Recommendations for Avatar:", recommender.recommend('Avatar'))
