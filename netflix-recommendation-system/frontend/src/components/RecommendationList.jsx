import React, { useRef } from 'react';
import MovieCard from './MovieCard';

const SKELETON_COUNT = 6;

const RecommendationList = ({ title, movies, onMovieClick, onPlay, loading }) => {
    const rowRef = useRef(null);

    const scroll = (direction) => {
        if (rowRef.current) {
            rowRef.current.scrollBy({ left: direction * 700, behavior: 'smooth' });
        }
    };

    if (loading) {
        return (
            <div className="row-wrapper">
                <div className="row-header">
                    <h2 className="section-title">{title}</h2>
                </div>
                <div className="movie-row">
                    {Array.from({ length: SKELETON_COUNT }).map((_, i) => (
                        <div key={i} className="skeleton-card" />
                    ))}
                </div>
            </div>
        );
    }

    if (!movies || movies.length === 0) return null;

    return (
        <div className="row-wrapper">
            <div className="row-header">
                <h2 className="section-title">{title}</h2>
                <a href="#" className="see-all" onClick={(e) => e.preventDefault()}>
                    See All →
                </a>
            </div>

            <div className="row-scroll-container">
                <button className="row-arrow left" onClick={() => scroll(-1)} aria-label="Scroll left">
                    ‹
                </button>

                <div className="movie-row" ref={rowRef}>
                    {movies.map((movie, index) => (
                        <MovieCard
                            key={movie.title || index}
                            movie={movie}
                            onClick={onMovieClick}
                            onPlay={onPlay}
                            index={index}
                        />
                    ))}
                </div>

                <button className="row-arrow right" onClick={() => scroll(1)} aria-label="Scroll right">
                    ›
                </button>
            </div>
        </div>
    );
};

export default RecommendationList;
