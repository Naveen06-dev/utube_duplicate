import { useState, useEffect } from 'react';
import './App.css';

const API_BASE = 'http://localhost:8000';

function App() {
  const [currentVideo, setCurrentVideo] = useState(null);
  const [recommendations, setRecommendations] = useState([]);
  const [allVideos, setAllVideos] = useState([]);
  const [loading, setLoading] = useState(true);

  // Initial Load
  // Initial Load
  const [view, setView] = useState('home'); // 'home', 'watch', 'history'
  const [history, setHistory] = useState([]);

  const fetchHistory = () => {
    fetch(`${API_BASE}/history/${USER_ID}`)
      .then(res => res.json())
      .then(data => setHistory(data))
      .catch(err => console.error("Failed to load history", err));
  };

  // Initial Load
  useEffect(() => {
    const startTime = Date.now();
    const MIN_LOADING_TIME = 2000; // 3 seconds minimum

    // Add timestamp to prevent caching
    fetch(`${API_BASE}/videos?t=${Date.now()}`)
      .then(res => res.json())
      .then(data => {
        setAllVideos(data);
        // Wait for remaining time to complete 5 seconds
        const elapsed = Date.now() - startTime;
        const remainingTime = Math.max(0, MIN_LOADING_TIME - elapsed);
        setTimeout(() => setLoading(false), remainingTime);
      })
      .catch(err => {
        console.error("Failed to fetch videos:", err);
        const elapsed = Date.now() - startTime;
        const remainingTime = Math.max(0, MIN_LOADING_TIME - elapsed);
        setTimeout(() => setLoading(false), remainingTime);
      });
  }, []);

  // Simple session ID for MVP (in production, use Auth)
  const USER_ID = "demo_user_123";

  const loadVideo = async (video) => {
    setCurrentVideo(video);
    setView('watch');

    // 1. Log Interaction (Real-time learning)
    try {
      await fetch(`${API_BASE}/interaction`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          user_id: USER_ID,
          video_id: video.id,
          action: "click"
        })
      });
    } catch (e) {
      console.warn("Analytics failed", e);
    }

    // 2. Fetch Personalized Recommendations
    try {
      const res = await fetch(`${API_BASE}/recommend/${video.id}?user_id=${USER_ID}`);
      const recs = await res.json();
      setRecommendations(recs);
    } catch (err) {
      console.error("Failed to fetch recommendations:", err);
    }
    window.scrollTo({ top: 0, behavior: 'smooth' });
  };

  /* SEARCH SUGGESTIONS LOGIC */
  const [searchQuery, setSearchQuery] = useState("");
  const [suggestions, setSuggestions] = useState([]);
  const [showSuggestions, setShowSuggestions] = useState(false);
  const [isSearching, setIsSearching] = useState(false);

  // Debounce search input to fetch suggestions
  useEffect(() => {
    // If empty, clear everything
    if (!searchQuery) {
      setSuggestions([]);
      setShowSuggestions(false);
      setIsSearching(false);
      return;
    }

    setIsSearching(true); // User is typing/waiting

    const delayDebounceFn = setTimeout(() => {
      if (searchQuery.length > 1) {
        fetch(`${API_BASE}/videos?q=${searchQuery}`)
          .then(res => res.json())
          .then(data => {
            // Limit to 8 suggestions to fit UI
            setSuggestions(data.slice(0, 8));
            setShowSuggestions(true);
            setIsSearching(false);
          })
          .catch(err => {
            console.error("Suggestion fetch failed", err);
            setIsSearching(false);
          });
      } else {
        setSuggestions([]);
        setShowSuggestions(false);
        setIsSearching(false);
      }
    }, 300);

    return () => clearTimeout(delayDebounceFn);
  }, [searchQuery]);

  const performSearch = (query, switchToHome = true) => {
    // Hide dropdown
    setShowSuggestions(false);

    fetch(`${API_BASE}/videos?q=${query}`)
      .then(res => res.json())
      .then(data => {
        setAllVideos(data); // Update the grid
        if (switchToHome) {
          setView('home');    // Show the grid with results only if explicit search
        }
      })
      .catch(err => {
        console.error("Search failed:", err);
      });
  }

  const handleSearch = (e) => {
    if (e.key === 'Enter') {
      performSearch(searchQuery);
    }
  };

  /* CATEGORY FILTER LOGIC */
  const [selectedCategory, setSelectedCategory] = useState("All");

  const filterByCategory = (category) => {
    setSelectedCategory(category);
    // Fetch filtered videos
    const url = category === "All" ? `${API_BASE}/videos` : `${API_BASE}/videos?category=${category}`;
    fetch(url)
      .then(res => res.json())
      .then(setAllVideos)
      .catch(err => console.error("Category filter failed", err));
  };

  const categories = ['All', 'Gaming', 'Tech', 'Music', 'Cooking', 'Travel', 'Comedy', 'Education', 'Sports', 'News'];

  // ============ SOCIAL FEATURES STATE ============
  const [likes, setLikes] = useState(0);
  const [dislikes, setDislikes] = useState(0);
  const [userLikeAction, setUserLikeAction] = useState(null); // 'like', 'dislike', or null
  const [isSubscribed, setIsSubscribed] = useState(false);
  const [subCount, setSubCount] = useState(0);
  const [comments, setComments] = useState([]);
  const [commentText, setCommentText] = useState('');

  // Fetch social data when video changes
  useEffect(() => {
    if (currentVideo) {
      // Fetch likes
      fetch(`${API_BASE}/likes/${currentVideo.id}?user_id=${USER_ID}`)
        .then(res => res.json())
        .then(data => {
          setLikes(data.likes);
          setDislikes(data.dislikes);
          setUserLikeAction(data.user_action);
        })
        .catch(console.error);

      // Fetch subscription status
      const channelId = currentVideo.channelTitle || currentVideo.id;
      fetch(`${API_BASE}/subscribed/${channelId}?user_id=${USER_ID}`)
        .then(res => res.json())
        .then(data => {
          setIsSubscribed(data.is_subscribed);
          setSubCount(data.subscriber_count);
        })
        .catch(console.error);

      // Fetch comments
      fetch(`${API_BASE}/comments/${currentVideo.id}`)
        .then(res => res.json())
        .then(data => setComments(data.comments || []))
        .catch(console.error);
    }
  }, [currentVideo]);

  // Like/Dislike Handler
  const handleLike = async (isLike) => {
    try {
      const res = await fetch(`${API_BASE}/like`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          user_id: USER_ID,
          video_id: currentVideo.id,
          is_like: isLike
        })
      });
      const data = await res.json();
      setLikes(data.likes);
      setDislikes(data.dislikes);
      setUserLikeAction(data.user_action);
    } catch (err) {
      console.error("Like failed:", err);
    }
  };

  // Subscribe Handler
  const handleSubscribe = async () => {
    const channelId = currentVideo.channelTitle || currentVideo.id;
    try {
      const res = await fetch(`${API_BASE}/subscribe`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          user_id: USER_ID,
          channel_id: channelId
        })
      });
      const data = await res.json();
      setIsSubscribed(data.action === 'subscribed');
      setSubCount(data.subscriber_count);
    } catch (err) {
      console.error("Subscribe failed:", err);
    }
  };

  // Add Comment Handler
  const handleAddComment = async () => {
    if (!commentText.trim()) return;

    try {
      const res = await fetch(`${API_BASE}/comment`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          user_id: USER_ID,
          video_id: currentVideo.id,
          text: commentText
        })
      });
      const data = await res.json();
      setComments([data.comment, ...comments]);
      setCommentText('');
    } catch (err) {
      console.error("Comment failed:", err);
    }
  };

  if (loading) return (
    <div className="loading-spinner">
      <div className="loader"></div>
    </div>
  );

  return (
    <div className="app-container">
      {/* Navbar */}
      <nav className="navbar">
        <div className="logo" onClick={() => {
          setView('home');
          setSearchQuery("");
          setSelectedCategory("All");
          // Reload initial 'all' videos if we were searching
          fetch(`${API_BASE}/videos`).then(r => r.json()).then(setAllVideos);
        }} style={{ cursor: 'pointer' }}>
          <span>Yeah</span><span className="logo-accent"></span>
        </div>

        <div className="search-container-wrapper">
          <div className={`search-bar ${showSuggestions ? 'active' : ''}`}>
            {/* Actionable Search Icon */}
            <span
              className="search-icon-left clickable"
              onClick={() => performSearch(searchQuery)}
              title="Search"
            >
              {isSearching ? <div className="spinner-small"></div> : '🔍'}
            </span>
            <input
              type="text"
              className="search-input"
              placeholder="Search specific topics..."
              value={searchQuery}
              onChange={(e) => setSearchQuery(e.target.value)}
              onKeyDown={handleSearch}
              onFocus={() => { if (suggestions.length > 0) setShowSuggestions(true); }}
              // Delayed hide to allow clicking suggestion
              onBlur={() => setTimeout(() => setShowSuggestions(false), 200)}
            />
            {/* Clear Button */}
            {searchQuery && (
              <span
                className="search-clear-btn"
                onClick={() => {
                  setSearchQuery("");
                  performSearch("", true); // Reset to all videos
                }}
              >
                ×
              </span>
            )}
          </div>

          {/* Suggestions Dropdown */}
          {showSuggestions && suggestions.length > 0 && (
            <div className="search-suggestions">
              {suggestions.map((video) => (
                <div
                  key={video.id}
                  className="suggestion-item"
                  onClick={() => {
                    setSearchQuery(video.title); // Update input text

                    // Priority 1: Play THIS specific video immediately
                    loadVideo(video);

                    // Priority 2: Also fill the grid with related search results
                    // We pass the title to search, but since we are playing one, 
                    // we might want to stay in 'watch' view or update recommendations?
                    // Let's just update the list but keep the user watching the video they clicked.
                    performSearch(video.title, false);
                  }}
                >
                  <span className="suggestion-icon">↗</span>
                  <span>{video.title}</span>
                </div>
              ))}
            </div>
          )}
        </div>

        <div className="navbar-actions" style={{ display: 'flex', gap: '16px', alignItems: 'center' }}>
          {/* History Button */}
          <div
            className="icon-btn clickable"
            onClick={() => {
              setView('history');
              fetchHistory();
            }}
            title="Watch History"
            style={{ fontSize: '1.2rem', padding: '8px' }}
          >
            🕒
          </div>

          <div className="user-icon">
            <div style={{ width: 35, height: 35, borderRadius: '50%', background: '#555' }}></div>
          </div>
        </div>
      </nav>

      {/* Category Pills (Only on Home View) */}
      {view === 'home' && (
        <div className="category-pills">
          {categories.map(cat => (
            <button
              key={cat}
              className={`pill ${selectedCategory === cat ? 'active' : ''}`}
              onClick={() => filterByCategory(cat)}
            >
              {cat}
            </button>
          ))}
        </div>
      )}

      <main className={`main-content ${view === 'watch' ? 'watch-view-layout' : ''}`}>
        {view === 'home' ? (
          /* HOME DASHBOARD GRID */
          <div className="video-grid">
            {allVideos.length > 0 ? (
              allVideos.map(video => (
                <div key={video.id} className="video-card-home" onClick={() => loadVideo(video)}>
                  <img src={video.thumbnail} alt={video.title} className="video-thumb-home" />
                  <div className="video-info-home">
                    <div className="video-avatar"></div>
                    <div className="video-text">
                      <div className="video-title-home">{video.title}</div>
                      <div className="video-meta-home">{video.category} • 2M views</div>
                    </div>
                  </div>
                </div>
              ))
            ) : (
              <div className="empty-search-state" style={{
                gridColumn: '1 / -1',
                textAlign: 'center',
                padding: '4rem',
                color: '#888'
              }}>
                <h2>😕 No results found</h2>
                <p>Try searching for "Gaming", "Music", "Tech", or "Cooking"</p>
              </div>
            )}
          </div>
        ) : view === 'history' ? (
          /* HISTORY VIEW */
          <div className="history-container">
            <div className="history-title">Watch History</div>
            {history.length > 0 ? (
              history.map((item, index) => (
                <div key={`${item.id}-${index}`} className="history-item" onClick={() => loadVideo(item)}>
                  <div className="history-thumb-container">
                    <img src={item.thumbnail} alt={item.title} className="history-thumb" />
                  </div>
                  <div className="history-info">
                    <div className="history-video-title">{item.title}</div>
                    <div className="history-meta">{item.category} • {item.description?.substring(0, 60)}...</div>
                    <div className="history-date">
                      <span>🕒 Watched on:</span>
                      {/* Format Date: "Feb 03, 2026 at 12:30 PM" */}
                      {item.watched_at ? new Date(item.watched_at).toLocaleString() : 'Just now'}
                    </div>
                  </div>
                </div>
              ))
            ) : (
              <div className="history-empty">
                <h3>No watch history found</h3>
                <p>Videos you watch will appear here.</p>
              </div>
            )}
          </div>
        ) : (
          /* WATCH PAGE */
          <>
            {/* Left: Video Player */}
            <div className="video-section">
              {currentVideo ? (
                <>
                  <div className="video-player-placeholder">
                    {currentVideo.videoUrl ? (
                      <iframe
                        className="video-player"
                        width="100%"
                        height="100%"
                        src={`${currentVideo.videoUrl}?autoplay=1&modestbranding=1&rel=0&origin=http://localhost:5173`}
                        title="YouTube video player"
                        frameBorder="0"
                        allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture"
                        sandbox="allow-scripts allow-same-origin allow-presentation"
                        allowFullScreen
                      ></iframe>
                    ) : (
                      <div className="error-placeholder">Video Not Available</div>
                    )}
                  </div>

                  {/* Professional Video Info Section */}
                  <div className="video-details-container">
                    <h1 className="video-main-title">{currentVideo.title}</h1>

                    <div className="video-meta-row">
                      <div className="channel-info">
                        <div className="channel-avatar-lg"></div>
                        <div className="channel-text">
                          <div className="channel-name">{currentVideo.channelTitle || 'Content Creator'}</div>
                          <div className="sub-count">{subCount > 0 ? `${subCount} subscriber${subCount > 1 ? 's' : ''}` : '0 subscribers'}</div>
                        </div>
                        <button
                          className={`subscribe-btn ${isSubscribed ? 'subscribed' : ''}`}
                          onClick={handleSubscribe}
                          style={isSubscribed ? { background: '#333', color: '#fff' } : {}}
                        >
                          {isSubscribed ? 'Subscribed ✓' : 'Subscribe'}
                        </button>
                      </div>

                      <div className="video-actions">
                        <div className="action-pill">
                          <span
                            className={`like-btn ${userLikeAction === 'like' ? 'active' : ''}`}
                            onClick={() => handleLike(true)}
                            style={userLikeAction === 'like' ? { background: '#065fd4', color: '#fff' } : {}}
                          >
                            👍 {likes > 0 ? likes : ''}
                          </span>
                          <div className="vert-divider"></div>
                          <span
                            className={`dislike-btn ${userLikeAction === 'dislike' ? 'active' : ''}`}
                            onClick={() => handleLike(false)}
                            style={userLikeAction === 'dislike' ? { background: '#333', color: '#fff' } : {}}
                          >
                            👎 {dislikes > 0 ? dislikes : ''}
                          </span>
                        </div>
                        <button className="action-btn">↗ Share</button>
                        <button className="action-btn">💾 Save</button>
                        <button className="action-circle">···</button>
                      </div>
                    </div>

                    <div className="video-description-box">
                      <div className="desc-stats">
                        <span>1,240,302 views</span> • <span>{currentVideo.category}</span> • <span>Jun 15, 2024</span>
                      </div>
                      <div className="tag-list">
                        {currentVideo.tags && currentVideo.tags.split(',').slice(0, 5).map((tag, i) => (
                          <span key={i} className="tag">#{tag.trim()}</span>
                        ))}
                      </div>
                      <p className="desc-text">
                        This is an AI-generated description for the video. In a real app, this would come from the database.
                        The Recommendation Engine uses these tags to find similar content for you!
                      </p>
                    </div>

                    {/* Comments Section */}
                    <div className="comments-section">
                      <h3>{comments.length} Comment{comments.length !== 1 ? 's' : ''}</h3>
                      <div className="add-comment">
                        <div className="user-avatar-sm"></div>
                        <input 
                          type="text" 
                          placeholder="Add a comment..." 
                          value={commentText}
                          onChange={(e) => setCommentText(e.target.value)}
                          onKeyPress={(e) => e.key === 'Enter' && handleAddComment()}
                        />
                        {commentText.trim() && (
                          <button 
                            onClick={handleAddComment}
                            style={{
                              background: '#065fd4',
                              color: '#fff',
                              border: 'none',
                              padding: '8px 16px',
                              borderRadius: '18px',
                              cursor: 'pointer',
                              marginLeft: '10px'
                            }}
                          >
                            Comment
                          </button>
                        )}
                      </div>
                      
                      {/* Comments List */}
                      {comments.map((comment, index) => (
                        <div key={index} className="comment-item">
                          <div className="user-avatar-sm" style={{ background: `hsl(${(comment.user_id?.charCodeAt(0) || 0) * 10}, 60%, 40%)` }}></div>
                          <div className="comment-text">
                            <div className="comment-header">
                              {comment.user_id} 
                              <span> • {new Date(comment.timestamp).toLocaleDateString()}</span>
                            </div>
                            <div className="comment-body">{comment.text}</div>
                          </div>
                        </div>
                      ))}
                      
                      {comments.length === 0 && (
                        <div style={{ textAlign: 'center', color: '#666', padding: '20px' }}>
                          Be the first to comment! 💬
                        </div>
                      )}
                    </div>
                  </div>
                </>
              ) : (
                <div>No video selected</div>
              )}
            </div>

            {/* Right: Recommendations */}
            <div className="recommendations">
              <div className="rec-title">Next Up</div>
              <div className="rec-list">
                {console.log("Rendering Recs:", recommendations)}
                {recommendations && recommendations.length > 0 ? (
                  recommendations.map((video) => (
                    <div
                      key={video.id}
                      className="rec-card"
                      onClick={() => loadVideo(video)}
                    >
                      <div className="rec-thumb-container">
                        <img src={video.thumbnail} alt={video.title} className="rec-thumb" />
                      </div>
                      <div className="rec-info">
                        <div className="rec-video-title">{video.title}</div>
                        <div className="rec-category">{video.category}</div>
                        <div className="rec-category">New</div>
                      </div>
                    </div>
                  ))
                ) : (
                  <div style={{ padding: 20, textAlign: 'center', color: '#666' }}>
                    <p>Loading recommendations...</p>
                  </div>
                )}
              </div>
            </div>
          </>
        )}
      </main>
    </div>
  );
}

export default App;
