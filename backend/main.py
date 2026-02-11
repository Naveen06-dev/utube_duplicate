from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from db import init_db, get_all_videos, get_video_by_id
from model import Recommender

# Deep Learning Recommender (TensorFlow-based)
try:
    from deep_recommender import get_deep_recommender, DeepRecommender
    DEEP_LEARNING_ENABLED = True
except ImportError as e:
    print(f"⚠️ Deep Learning module not available: {e}")
    DEEP_LEARNING_ENABLED = False

app = FastAPI(
    title="YouTube Recommendation Engine API",
    description="Real-time video recommendations powered by Deep Learning",
    version="2.0.0"
)

# Enable CORS for frontend communication
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # In production, restrict this to the frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize DB and ML Models
init_db()
recommender = Recommender()  # Fallback TF-IDF recommender

# Initialize Deep Learning Recommender
deep_recommender = None
if DEEP_LEARNING_ENABLED:
    try:
        deep_recommender = get_deep_recommender()
        print(f"🧠 Deep Learning Recommender: {'✅ Loaded' if deep_recommender.is_initialized else '⚠️ Fallback mode'}")
    except Exception as e:
        print(f"⚠️ Could not initialize Deep Recommender: {e}")

print(f"Server initialized. Model trained on {len(recommender.df)} videos.")

@app.get("/")
def read_root():
    return {"message": "YouTube Recommender API is running"}

@app.get("/videos")
def get_videos(q: str = None, category: str = None):
    """Return all available videos, optionally filtered by search query or category."""
    all_videos = get_all_videos()
    
    # 1. Category Filtering
    if category and category != "All":
        all_videos = [v for v in all_videos if v['category'] == category]
    
    # 2. Search Filtering
    if q:
        query = q.lower()
        # Filter videos where title or tags match the query
        all_videos = [
            v for v in all_videos 
            if query in v['title'].lower() or query in v.get('tags', '').lower()
        ]
        
    return all_videos

@app.get("/videos/{video_id}")
def get_video(video_id: str):
    """Return a specific video by ID."""
    video = get_video_by_id(video_id)
    if not video:
        raise HTTPException(status_code=404, detail="Video not found")
    return video

from pydantic import BaseModel

class InteractionRequest(BaseModel):
    user_id: str
    video_id: str
    action: str = "click"

@app.post("/interaction")
def track_interaction(request: InteractionRequest):
    """Log user interaction for personalization."""
    from db import log_interaction
    log_interaction(request.user_id, request.video_id, request.action)
    return {"status": "success"}

@app.get("/recommend/{video_id}")
def recommend(video_id: str, user_id: str = "guest_user", use_deep_learning: bool = True):
    """
    Return recommended videos using Deep Learning + Hybrid logic.
    
    The recommendation pipeline:
    1. Deep Learning Candidate Generation (if available)
    2. Content-based similarity scoring
    3. User interest personalization
    4. Popularity weighting
    
    Args:
        video_id: Current video being watched
        user_id: User identifier for personalization
        use_deep_learning: Whether to use DL model (for A/B testing)
    """
    from db import get_user_history
    
    video = get_video_by_id(video_id)
    if not video:
        raise HTTPException(status_code=404, detail="Video not found")
    
    # Get all videos and user history
    all_videos = get_all_videos()
    user_history = get_user_history(user_id)
    
    # Try Deep Learning Recommender first
    if use_deep_learning and deep_recommender and deep_recommender.is_initialized:
        try:
            recommendations = deep_recommender.get_deep_recommendations(
                current_video_id=video_id,
                user_id=user_id,
                videos=all_videos,
                user_history=user_history,
                top_n=50
            )
            if recommendations:
                return recommendations
        except Exception as e:
            print(f"⚠️ Deep Learning recommendation failed: {e}, falling back to TF-IDF")
    
    # Fallback to TF-IDF recommender
    recommender.refresh_data()
    recommendations = recommender.get_recommendations(video_id, user_id=user_id)
    return recommendations

@app.get("/history/{user_id}")
def get_history(user_id: str):
    """Return watched video history for a user."""
    from db import get_enriched_history
    return get_enriched_history(user_id)

@app.get("/sync")
def sync_data():
    """Force sync with YouTube API."""
    from db import sync_youtube_to_db
    from model import Recommender
    sync_youtube_to_db()
    # Re-initialize recommender to pick up new data
    global recommender, deep_recommender
    recommender = Recommender()
    
    # Refresh deep recommender's video index
    if deep_recommender and deep_recommender.is_initialized:
        deep_recommender.build_video_index(get_all_videos())
    
    return {"status": "Database updated with real-time YouTube data"}

@app.get("/status")
def get_status():
    """
    Get the status of the recommendation engine.
    Useful for debugging and monitoring.
    """
    return {
        "api_version": "2.0.0",
        "deep_learning_available": DEEP_LEARNING_ENABLED,
        "deep_learning_model_loaded": deep_recommender.is_initialized if deep_recommender else False,
        "total_videos": len(recommender.df) if hasattr(recommender, 'df') else 0,
        "recommendation_mode": "deep_learning" if (deep_recommender and deep_recommender.is_initialized) else "tfidf_hybrid"
    }

@app.get("/clear")
def clear_youtube_data():
    """Clear synced YouTube videos and use mock data instead."""
    from db import clear_synced_videos
    from model import Recommender
    
    clear_synced_videos()
    
    # Re-initialize recommender with mock data
    global recommender
    recommender = Recommender()
    
    return {"status": "Cleared synced videos - now using verified mock data", "total_videos": len(recommender.df)}

# ============ SOCIAL FEATURES ============
# In-memory storage for demo (in production, use database)
_likes = {}  # {video_id: {user_id: True/False}}
_subscriptions = {}  # {channel_id: [user_ids]}
_comments = {}  # {video_id: [{user_id, text, timestamp}]}

class LikeRequest(BaseModel):
    user_id: str
    video_id: str
    is_like: bool  # True = like, False = dislike

class CommentRequest(BaseModel):
    user_id: str
    video_id: str
    text: str

class SubscribeRequest(BaseModel):
    user_id: str
    channel_id: str

@app.post("/like")
def like_video(request: LikeRequest):
    """Like or dislike a video."""
    if request.video_id not in _likes:
        _likes[request.video_id] = {}
    
    _likes[request.video_id][request.user_id] = request.is_like
    
    # Count likes and dislikes
    video_likes = _likes.get(request.video_id, {})
    like_count = sum(1 for v in video_likes.values() if v == True)
    dislike_count = sum(1 for v in video_likes.values() if v == False)
    
    return {
        "status": "success",
        "likes": like_count,
        "dislikes": dislike_count,
        "user_action": "like" if request.is_like else "dislike"
    }

@app.get("/likes/{video_id}")
def get_likes(video_id: str, user_id: str = "guest"):
    """Get like/dislike counts and user's current action."""
    video_likes = _likes.get(video_id, {})
    like_count = sum(1 for v in video_likes.values() if v == True)
    dislike_count = sum(1 for v in video_likes.values() if v == False)
    user_action = None
    if user_id in video_likes:
        user_action = "like" if video_likes[user_id] else "dislike"
    
    return {
        "likes": like_count,
        "dislikes": dislike_count,
        "user_action": user_action
    }

@app.post("/subscribe")
def subscribe_channel(request: SubscribeRequest):
    """Subscribe or unsubscribe from a channel."""
    if request.channel_id not in _subscriptions:
        _subscriptions[request.channel_id] = set()
    
    if request.user_id in _subscriptions[request.channel_id]:
        _subscriptions[request.channel_id].remove(request.user_id)
        action = "unsubscribed"
    else:
        _subscriptions[request.channel_id].add(request.user_id)
        action = "subscribed"
    
    return {
        "status": "success",
        "action": action,
        "subscriber_count": len(_subscriptions[request.channel_id])
    }

@app.get("/subscribed/{channel_id}")
def check_subscription(channel_id: str, user_id: str = "guest"):
    """Check if user is subscribed to a channel."""
    subs = _subscriptions.get(channel_id, set())
    return {
        "is_subscribed": user_id in subs,
        "subscriber_count": len(subs)
    }

@app.post("/comment")
def add_comment(request: CommentRequest):
    """Add a comment to a video."""
    from datetime import datetime
    
    if request.video_id not in _comments:
        _comments[request.video_id] = []
    
    comment = {
        "user_id": request.user_id,
        "text": request.text,
        "timestamp": datetime.now().isoformat(),
        "likes": 0
    }
    _comments[request.video_id].insert(0, comment)  # Newest first
    
    return {
        "status": "success",
        "comment": comment,
        "total_comments": len(_comments[request.video_id])
    }

@app.get("/comments/{video_id}")
def get_comments(video_id: str):
    """Get all comments for a video."""
    comments = _comments.get(video_id, [])
    return {
        "comments": comments,
        "total": len(comments)
    }
