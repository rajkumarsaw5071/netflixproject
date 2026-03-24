import React, { useEffect, useCallback } from 'react';
import { motion, AnimatePresence } from 'framer-motion';

const TrailerModal = ({ title, trailerData, onClose }) => {

    // Close on Escape key
    const handleKeyDown = useCallback((e) => {
        if (e.key === 'Escape') onClose();
    }, [onClose]);

    useEffect(() => {
        document.addEventListener('keydown', handleKeyDown);
        document.body.style.overflow = 'hidden';
        return () => {
            document.removeEventListener('keydown', handleKeyDown);
            document.body.style.overflow = '';
        };
    }, [handleKeyDown]);

    if (!trailerData) return null;

    const isFound = trailerData.found;

    return (
        <AnimatePresence>
            <motion.div
                className="trailer-overlay"
                initial={{ opacity: 0 }}
                animate={{ opacity: 1 }}
                exit={{ opacity: 0 }}
                transition={{ duration: 0.25 }}
                onClick={onClose}
            >
                <motion.div
                    className="trailer-modal"
                    initial={{ scale: 0.85, opacity: 0 }}
                    animate={{ scale: 1, opacity: 1 }}
                    exit={{ scale: 0.85, opacity: 0 }}
                    transition={{ duration: 0.3, ease: [0.4, 0, 0.2, 1] }}
                    onClick={(e) => e.stopPropagation()}
                >
                    {/* Header */}
                    <div className="trailer-header">
                        <div className="trailer-title-row">
                            <span className="trailer-n-badge">N</span>
                            <h2 className="trailer-movie-title">{title}</h2>
                            <span className="trailer-subtitle">{isFound ? 'Official Trailer' : 'Trailer Not Found'}</span>
                        </div>
                        <button
                            className="trailer-close-btn"
                            onClick={onClose}
                            aria-label="Close trailer"
                        >
                            ✕
                        </button>
                    </div>

                    {/* Content Area */}
                    <div className="trailer-iframe-wrap">
                        {isFound ? (
                            <iframe
                                className="trailer-iframe"
                                src={trailerData.embed_url}
                                title={`${title} Trailer`}
                                frameBorder="0"
                                allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share"
                                allowFullScreen
                            />
                        ) : (
                            /* Fallback UI inside the modal */
                            <div className="trailer-fallback-content">
                                <div className="fallback-icon">🎬</div>
                                <h3>Trailer not found on TMDB</h3>
                                <p>We couldn't get the official trailer for <strong>{title}</strong> right now, but you can still watch it on YouTube.</p>
                                <div className="fallback-actions">
                                    <a
                                        href={trailerData.fallback_url}
                                        target="_blank"
                                        rel="noopener noreferrer"
                                        className="btn-fallback-yt"
                                    >
                                        ▶ Watch on YouTube
                                    </a>
                                </div>
                            </div>
                        )}
                    </div>

                    {/* Footer actions */}
                    <div className="trailer-footer">
                        {isFound ? (
                            <a
                                href={`https://www.youtube.com/watch?v=${trailerData.trailer_key}`}
                                target="_blank"
                                rel="noopener noreferrer"
                                className="trailer-yt-link"
                            >
                                ▶ Watch on YouTube
                            </a>
                        ) : (
                            <div /> /* Empty space if not found */
                        )}
                        <button className="trailer-footer-close" onClick={onClose}>
                            Close
                        </button>
                    </div>
                </motion.div>
            </motion.div>
        </AnimatePresence>
    );
};

export default TrailerModal;
