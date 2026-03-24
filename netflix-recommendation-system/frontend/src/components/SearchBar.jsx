import React, { useState, useEffect, useRef } from 'react';

const SearchBar = ({ movies, onSearch, navMode = false }) => {
    const [query, setQuery] = useState('');
    const [suggestions, setSuggestions] = useState([]);
    const [showSuggestions, setShowSuggestions] = useState(false);
    const [isOpen, setIsOpen] = useState(false);
    const inputRef = useRef(null);

    useEffect(() => {
        if (query.trim()) {
            const filtered = movies
                .filter(m => m.toLowerCase().includes(query.toLowerCase()))
                .slice(0, 7);
            setSuggestions(filtered);
            setShowSuggestions(true);
        } else {
            setSuggestions([]);
            setShowSuggestions(false);
        }
    }, [query, movies]);

    const handleSelect = (movie) => {
        setQuery(movie);
        setShowSuggestions(false);
        onSearch(movie);
        if (navMode) setIsOpen(false);
    };

    const handleKeyDown = (e) => {
        if (e.key === 'Enter' && query) {
            onSearch(query);
            setShowSuggestions(false);
            if (navMode) setIsOpen(false);
        }
        if (e.key === 'Escape') {
            setShowSuggestions(false);
            if (navMode) setIsOpen(false);
        }
    };

    const toggleOpen = () => {
        setIsOpen(o => {
            if (!o) setTimeout(() => inputRef.current?.focus(), 50);
            return !o;
        });
    };

    // ── Nav mode: collapsible icon + expanding input ──────────
    if (navMode) {
        return (
            <div className="search-overlay">
                <button
                    className="nav-search-icon"
                    onClick={toggleOpen}
                    aria-label="Search"
                    title="Search movies"
                >
                    🔍
                </button>
                <input
                    ref={inputRef}
                    type="text"
                    className={`search-expand-input ${isOpen ? 'open' : ''}`}
                    placeholder="Titles, people, genres…"
                    value={query}
                    onChange={(e) => setQuery(e.target.value)}
                    onKeyDown={handleKeyDown}
                    onBlur={() => setTimeout(() => setShowSuggestions(false), 200)}
                />
                {showSuggestions && suggestions.length > 0 && (
                    <ul className="suggestions">
                        {suggestions.map((m, i) => (
                            <li key={i} className="suggestion-item" onMouseDown={() => handleSelect(m)}>
                                {m}
                            </li>
                        ))}
                    </ul>
                )}
            </div>
        );
    }

    // ── Default hero mode ─────────────────────────────────────
    return (
        <div className="search-container" style={{ position: 'relative' }}>
            <div className="search-input-wrap">
                <input
                    type="text"
                    className="search-input"
                    placeholder="Search a movie for recommendations…"
                    value={query}
                    onChange={(e) => setQuery(e.target.value)}
                    onKeyDown={handleKeyDown}
                    onBlur={() => setTimeout(() => setShowSuggestions(false), 200)}
                    onFocus={() => query && setShowSuggestions(true)}
                />
                <button className="search-btn" onClick={() => onSearch(query)} aria-label="Search">
                    ▶
                </button>
            </div>

            {showSuggestions && suggestions.length > 0 && (
                <ul className="suggestions" style={{ top: 'calc(100% + 4px)', left: 0 }}>
                    {suggestions.map((m, i) => (
                        <li key={i} className="suggestion-item" onMouseDown={() => handleSelect(m)}>
                            {m}
                        </li>
                    ))}
                </ul>
            )}
        </div>
    );
};

export default SearchBar;
