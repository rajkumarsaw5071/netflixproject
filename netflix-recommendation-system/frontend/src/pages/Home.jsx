import React, { useState, useEffect, useRef } from 'react';
import SearchBar from '../components/SearchBar';
import RecommendationList from '../components/RecommendationList';
import TrailerModal from '../components/TrailerModal';
import { fetchMovies, getRecommendations, getTrailer, fetchTrending, searchMovies } from '../api';

// Curated featured movies for the hero section (rotate randomly)
const FEATURED_MOVIES = [
    {
        id: 27205,
        title: 'Inception',
        backdrop: 'https://image.tmdb.org/t/p/original/s3TBrRGB1iav7gFOCNx3H31MoES.jpg',
        description: 'A thief who steals corporate secrets through the use of dream-sharing technology is given the inverse task of planting an idea into the mind of a C.E.O.',
        year: '2010',
        duration: '2h 28m',
        genres: ['Sci-Fi', 'Action', 'Thriller'],
        age: 'PG-13',
    },
    {
        id: 19995,
        title: 'Avatar',
        backdrop: 'https://image.tmdb.org/t/p/original/jRXYjXNq0Cs2TcJjLkki24MLp7u.jpg',
        description: 'A paraplegic Marine dispatched to the moon Pandora on a unique mission becomes torn between following his orders and protecting the world he feels is his home.',
        year: '2009',
        duration: '2h 42m',
        genres: ['Sci-Fi', 'Adventure'],
        age: 'PG-13',
    },
    {
        id: 157336,
        title: 'Interstellar',
        backdrop: 'https://image.tmdb.org/t/p/original/pbrkL804c8yAv3zBZR4QPEafpAR.jpg',
        description: "A team of explorers travel through a wormhole in space in an attempt to ensure humanity's survival.",
        year: '2014',
        duration: '2h 49m',
        genres: ['Sci-Fi', 'Drama'],
        age: 'PG-13',
    },
];

const ROW_SECTIONS = [
    { id: 'trending', label: '🔥 Trending Now', searchQuery: 'Avatar' },
    { id: 'action', label: '💥 Action & Adventure', searchQuery: 'The Dark Knight' },
    { id: 'scifi', label: '🚀 Sci-Fi Picks', searchQuery: 'Inception' },
    { id: 'drama', label: '🎭 Award-Winning Drama', searchQuery: 'Interstellar' },
];

const Home = () => {
    const [allMovies, setAllMovies] = useState([]);
    const [recommendations, setRecommendations] = useState([]);
    const [trendingMovies, setTrendingMovies] = useState([]);
    const [searchResults, setSearchResults] = useState([]);
    const [rowData, setRowData] = useState({});
    const [loading, setLoading] = useState(false);
    const [searchQuery, setSearchQuery] = useState('');
    const [isSearching, setIsSearching] = useState(false);
    const [isScrolled, setIsScrolled] = useState(false);
    const [featuredIdx, setFeaturedIdx] = useState(0);

    // ── Trailer state ──────────────────────────────────────────
    const [trailerOpen, setTrailerOpen] = useState(false);
    const [trailerTitle, setTrailerTitle] = useState('');
    const [trailerData, setTrailerData] = useState(null);
    const [trailerLoading, setTrailerLoading] = useState(false);

    const featured = FEATURED_MOVIES[featuredIdx];

    useEffect(() => {
        const loadInitialData = async () => {
            setLoading(true);
            try {
                const [movies, trending] = await Promise.all([
                    fetchMovies(),
                    fetchTrending()
                ]);
                setAllMovies(movies);
                setTrendingMovies(trending);

                // Load all row sections in parallel
                const results = await Promise.all(
                    ROW_SECTIONS.map(s => getRecommendations(s.searchQuery))
                );
                const data = {};
                ROW_SECTIONS.forEach((s, i) => { data[s.id] = results[i]; });
                setRowData(data);
            } catch (err) {
                console.error("Error loading initial data:", err);
            } finally {
                setLoading(false);
            }
        };
        loadInitialData();

        const handleScroll = () => setIsScrolled(window.scrollY > 50);
        window.addEventListener('scroll', handleScroll);
        return () => window.removeEventListener('scroll', handleScroll);
    }, []);

    // Rotate featured movie every 8 seconds
    useEffect(() => {
        const timer = setInterval(() => {
            setFeaturedIdx(i => (i + 1) % FEATURED_MOVIES.length);
        }, 8000);
        return () => clearInterval(timer);
    }, []);

    // ── Handlers ───────────────────────────────────────────────
    const handleSearch = async (title) => {
        if (!title) {
            setIsSearching(false);
            setSearchQuery('');
            setSearchResults([]);
            return;
        }
        setLoading(true);
        setIsSearching(true);
        setSearchQuery(title);
        try {
            const results = await searchMovies(title);
            setSearchResults(results);
        } catch (err) {
            console.error("Search error:", err);
        } finally {
            setLoading(false);
        }
        window.scrollTo({ top: window.innerHeight * 0.85, behavior: 'smooth' });
    };

    const handlePlay = async (title, movieId = null) => {
        setTrailerTitle(title);
        setTrailerData(null);
        setTrailerOpen(true);
        setTrailerLoading(true);
        try {
            const data = await getTrailer(title, movieId);
            setTrailerData(data);
        } catch (err) {
            console.error("Trailer fetch error:", err);
            // Even on error, show the modal with a generic fallback
            setTrailerData({
                found: false,
                fallback_url: `https://www.youtube.com/results?search_query=${encodeURIComponent(title + ' official trailer')}`
            });
        } finally {
            setTrailerLoading(false);
        }
    };

    const handleCloseTrailer = () => {
        setTrailerOpen(false);
        setTrailerData(null);
        setTrailerTitle('');
    };

    return (
        <div className="app-container">
            {/* ── Navbar ───────────────────────────────────────────── */}
            <nav className={`navbar ${isScrolled ? 'scrolled' : ''}`}>
                <div className="navbar-left">
                    <span className="logo">NETFLIX</span>
                    <ul className="nav-links">
                        <li><a href="#" className="active">Home</a></li>
                        <li><a href="#">Movies</a></li>
                        <li><a href="#">TV Shows</a></li>
                        <li><a href="#">My List</a></li>
                    </ul>
                </div>
                <div className="navbar-right">
                    <SearchBar movies={allMovies} onSearch={handleSearch} navMode />
                    <button className="nav-bell-icon" title="Notifications">
                        🔔
                        <span className="notification-dot" />
                    </button>
                    <div className="nav-avatar" title="Profile">RJ</div>
                </div>
            </nav>

            {/* ── Hero ─────────────────────────────────────────────── */}
            <section className="hero">
                <div
                    className="hero-backdrop"
                    style={{ backgroundImage: `url(${featured.backdrop})` }}
                />
                <div className="hero-gradient" />

                <div className="hero-content">
                    <div className="hero-featured-tag">
                        <span className="tag-n-logo">N</span>
                        FEATURED FILM
                    </div>

                    <h1 className="hero-title">{featured.title}</h1>

                    <div className="hero-meta">
                        <span className="hero-badge age">{featured.age}</span>
                        <span className="hero-year">{featured.year}</span>
                        <span className="hero-duration">{featured.duration}</span>
                        {featured.genres.map(g => (
                            <span key={g} className="hero-genre-pill">{g}</span>
                        ))}
                    </div>

                    <p className="hero-description">{featured.description}</p>

                    <div className="hero-buttons">
                        <button
                            className={`btn btn-play ${trailerLoading ? 'loading' : ''}`}
                            onClick={() => handlePlay(featured.title, featured.id)}
                            disabled={trailerLoading}
                        >
                            {trailerLoading ? '⏳ Loading…' : '▶ Play Trailer'}
                        </button>
                        <button className="btn btn-info" onClick={() => handleSearch(featured.title)}>
                            ℹ More Info
                        </button>
                    </div>
                </div>
            </section>

            {/* ── Main Content ─────────────────────────────────────── */}
            <main className="movie-section">
                {isSearching ? (
                    /* Search results view */
                    loading ? (
                        <div className="loading-overlay">
                            <div className="netflix-spinner"></div>
                            <p className="loading-text">Searching Netflix...</p>
                        </div>
                    ) : (
                        <RecommendationList
                            title={`🔍 Results for "${searchQuery}"`}
                            movies={searchResults}
                            onMovieClick={handleSearch}
                            onPlay={handlePlay}
                            loading={false}
                        />
                    )
                ) : (
                    /* Dashboard view */
                    <>
                        {/* Trending Row - Primary Focus */}
                        <RecommendationList
                            title="🔥 Weekly Trending"
                            movies={trendingMovies}
                            onMovieClick={handleSearch}
                            onPlay={handlePlay}
                            loading={loading && trendingMovies.length === 0}
                        />

                        {/* Static categories */}
                        {ROW_SECTIONS.map(section => (
                            <RecommendationList
                                key={section.id}
                                title={section.label}
                                movies={rowData[section.id] || []}
                                onMovieClick={handleSearch}
                                onPlay={handlePlay}
                                loading={!rowData[section.id]}
                            />
                        ))}
                    </>
                )}
            </main>

            {/* ── Trailer Modal ─────────────────────────────────────── */}
            {trailerOpen && (
                trailerLoading ? (
                    /* Loading overlay while fetching trailer key */
                    <div className="trailer-overlay" onClick={handleCloseTrailer}>
                        <div className="trailer-modal" onClick={e => e.stopPropagation()} style={{ maxWidth: 500 }}>
                            <div className="trailer-header">
                                <div className="trailer-title-row">
                                    <span className="trailer-n-badge">N</span>
                                    <h2 className="trailer-movie-title">{trailerTitle}</h2>
                                </div>
                                <button className="trailer-close-btn" onClick={handleCloseTrailer}>✕</button>
                            </div>
                            <div className="trailer-loading">
                                <div className="loader" />
                                <span>Fetching trailer…</span>
                            </div>
                        </div>
                    </div>
                ) : (
                    <TrailerModal
                        title={trailerTitle}
                        trailerData={trailerData}
                        onClose={handleCloseTrailer}
                    />
                )
            )}

            {/* ── Footer ───────────────────────────────────────────── */}
            <footer className="footer">
                <div className="footer-links">
                    <a href="#">Audio Description</a>
                    <a href="#">Help Centre</a>
                    <a href="#">Gift Cards</a>
                    <a href="#">Media Centre</a>
                    <a href="#">Investor Relations</a>
                    <a href="#">Jobs</a>
                    <a href="#">Cookie Preferences</a>
                    <a href="#">Privacy</a>
                    <a href="#">Terms of Use</a>
                    <a href="#">Contact Us</a>
                </div>
                <p>© 2024 Netflix Clone · Recommendation Engine by AI</p>
            </footer>
        </div>
    );
};

export default Home;
