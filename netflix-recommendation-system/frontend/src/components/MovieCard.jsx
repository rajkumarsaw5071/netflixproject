import React from 'react';
import { motion } from 'framer-motion';

const PLACEHOLDER = (title) =>
    `https://via.placeholder.com/300x450/1a1a1a/e50914?text=${encodeURIComponent(title?.slice(0, 12) || 'Movie')}`;

const MovieCard = ({ movie, onClick, onPlay, index = 0 }) => {
    const posterSrc = movie.poster || PLACEHOLDER(movie.title);

    const handleCardClick = () => onClick(movie.title);

    const handlePlayClick = (e) => {
        e.stopPropagation();
        if (onPlay) {
            onPlay(movie.title, movie.id);
        } else {
            onClick(movie.title);
        }
    };

    return (
        <motion.div
            className="movie-card"
            initial={{ opacity: 0, scale: 0.9 }}
            animate={{ opacity: 1, scale: 1 }}
            whileHover={{ scale: 1.05, zIndex: 50 }}
            transition={{ duration: 0.3, delay: Math.min(index * 0.04, 0.5) }}
            onClick={handleCardClick}
        >
            <div className="movie-thumbnail-wrap">
                <img
                    src={posterSrc}
                    alt={movie.title}
                    className="movie-thumbnail"
                    loading="lazy"
                    onError={(e) => { e.target.src = PLACEHOLDER(movie.title); }}
                />
                <div className="card-play-overlay">
                    <button className="play-icon-btn" onClick={handlePlayClick}>▶</button>
                </div>
            </div>

            {/* Hover reveal panel - similar to Netflix preview */}
            <div className="movie-hover-panel">
                <div className="hover-panel-actions">
                    <button
                        className="hover-action-btn play"
                        title="Play Trailer"
                        onClick={handlePlayClick}
                    >
                        ▶
                    </button>
                    <button className="hover-action-btn like" title="Like" onClick={(e) => e.stopPropagation()}>👍</button>
                    <button className="hover-action-btn add" title="Add to List" onClick={(e) => e.stopPropagation()}>＋</button>
                    <button className="hover-action-btn more" title="More Info" onClick={handleCardClick}>⌄</button>
                </div>
                <div className="hover-panel-title">
                    {movie.title}
                </div>
                <div className="hover-panel-meta">
                    <span className="hover-rating">
                        {movie.rating ? `★ ${Math.round(movie.rating * 10) / 10}` : '★ 7.5'}
                    </span>
                    <span className="hover-age-badge">
                        {movie.age || 'PG-13'}
                    </span>
                    <span className="hover-year">
                        {movie.release_date ? new Date(movie.release_date).getFullYear() : '2023'}
                    </span>
                </div>
                <div className="hover-panel-genre">
                    {movie.genre || 'Action • Sci-Fi • Drama'}
                </div>
            </div>
        </motion.div>
    );
};

export default MovieCard;
