"""
Database module for YouTube Recommendation Engine.
Supports: In-Memory storage, YouTube Data API, and optional Firebase/Firestore.
"""

import os
import sys
from datetime import datetime
from googleapiclient.discovery import build

# ============ CONFIGURATION ============
YOUTUBE_API_KEY = "AIzaSyCSG-2Koa_OIOQKV4WaMdpXdLqR12Dyzgo"

# ============ IN-MEMORY STORAGE ============
# This replaces Firebase when running locally
_youtube_videos = []  # Stores fetched YouTube videos
_user_interactions = []  # Stores user watch history

youtube = None

# ============ YOUTUBE CLIENT ============
def get_youtube_client():
    """Initialize and return YouTube API client."""
    global youtube
    if youtube is None:
        try:
            youtube = build('youtube', 'v3', developerKey=YOUTUBE_API_KEY)
            print("✅ YouTube API client initialized")
        except Exception as e:
            print(f"❌ Failed to initialize YouTube client: {e}")
            return None
    return youtube

# ============ INITIALIZATION ============
def init_db():
    """Initialize the database (in-memory mode)."""
    print("[INFO] Running in IN-MEMORY mode (no external database required)")
    print("[INFO] YouTube API is available for fetching real videos")
    return True

def clear_synced_videos():
    """Clear all YouTube synced videos and use mock data instead."""
    global _youtube_videos
    _youtube_videos = []
    print("[INFO] Cleared synced videos - now using mock data")
    return True

# ============ YOUTUBE API FUNCTIONS ============
def fetch_youtube_videos(query="trending", max_results=10, category_name="YouTube"):
    """
    Fetch videos from YouTube Data API.
    
    Args:
        query: Search query string
        max_results: Maximum number of results (max 50 per API call)
        category_name: Category label for the videos
        
    Returns:
        List of video dictionaries
    """
    client = get_youtube_client()
    if not client:
        print("⚠️ YouTube client not available")
        return []

    try:
        print(f"🔍 Fetching '{query}' from YouTube...")
        request = client.search().list(
            part="snippet",
            maxResults=min(max_results, 50),  # API limit is 50
            q=query,
            type="video",
            videoEmbeddable="true",  # Only get embeddable videos
            safeSearch="moderate"
        )
        response = request.execute()
        
        videos = []
        for item in response.get("items", []):
            video_id = item["id"]["videoId"]
            snippet = item["snippet"]
            
            video = {
                "id": video_id,
                "title": snippet["title"],
                "thumbnail": snippet["thumbnails"]["high"]["url"],
                "category": category_name,
                "tags": f"{snippet['title']}, {snippet.get('description', '')[:200]}",
                "description": snippet.get("description", "")[:500],
                "videoUrl": f"https://www.youtube.com/embed/{video_id}",
                "channelTitle": snippet.get("channelTitle", "Unknown"),
                "publishedAt": snippet.get("publishedAt", "")
            }
            videos.append(video)
        
        print(f"   ✅ Fetched {len(videos)} videos for '{query}'")
        return videos
        
    except Exception as e:
        print(f"❌ Error fetching from YouTube: {e}")
        return []

def sync_youtube_to_db():
    """
    Fetch fresh videos from YouTube API and store in memory.
    This replaces the mock data with real YouTube videos.
    """
    global _youtube_videos
    
    print("\n" + "="*50)
    print("🔄 SYNCING REAL-TIME DATA FROM YOUTUBE")
    print("="*50)
    
    # Categories to fetch with proper labels
    categories = [
        ("coding tutorial python", "Education", 8),
        ("gaming highlights 2024", "Gaming", 8),
        ("cooking recipe easy", "Cooking", 6),
        ("music hits 2024", "Music", 6),
        ("tech review gadgets", "Tech", 6),
        ("travel vlog adventure", "Travel", 6),
        ("fitness workout home", "Health", 6),
        ("comedy funny videos", "Comedy", 5),
        ("sports highlights", "Sports", 5),
        ("news today world", "News", 4),
    ]
    
    all_videos = []
    
    for query, category, count in categories:
        videos = fetch_youtube_videos(query=query, max_results=count, category_name=category)
        all_videos.extend(videos)
    
    if all_videos:
        _youtube_videos = all_videos
        print("\n" + "="*50)
        print(f"✅ SYNC COMPLETE: {len(_youtube_videos)} videos loaded!")
        print("="*50 + "\n")
        return {"status": "success", "count": len(_youtube_videos)}
    else:
        print("⚠️ No videos fetched. Check your API key.")
        return {"status": "failed", "count": 0}

# ============ VIDEO RETRIEVAL ============
def get_all_videos():
    """
    Get all available videos.
    Priority: YouTube API videos > Mock data
    """
    global _youtube_videos
    
    # If we have YouTube videos in memory, use them
    if _youtube_videos:
        return _youtube_videos
    
    # Otherwise, fall back to mock data
    from data import VIDEO_DATA
    return VIDEO_DATA

def get_video_by_id(video_id):
    """Get a specific video by its ID."""
    # Check YouTube videos first
    if _youtube_videos:
        for video in _youtube_videos:
            if video["id"] == video_id:
                return video
    
    # Fall back to mock data
    from data import VIDEO_DATA
    return next((item for item in VIDEO_DATA if item["id"] == video_id), None)

# ============ USER INTERACTIONS (IN-MEMORY) ============
def log_interaction(user_id, video_id, action_type="click"):
    """Log a user interaction to in-memory storage."""
    global _user_interactions
    
    interaction = {
        "user_id": user_id,
        "video_id": video_id,
        "action": action_type,
        "timestamp": datetime.now().isoformat()
    }
    _user_interactions.append(interaction)
    print(f"📝 Logged: {user_id} -> {action_type} -> {video_id}")

def get_user_history(user_id):
    """Fetch all interactions for a specific user."""
    return [i for i in _user_interactions if i["user_id"] == user_id]

def get_enriched_history(user_id):
    """Fetch history with full video details and timestamps."""
    history = get_user_history(user_id)
    
    # Sort by timestamp (newest first)
    history.sort(key=lambda x: x.get('timestamp', ''), reverse=True)
    
    enriched = []
    seen_ids = set()
    
    for item in history:
        vid_id = item.get('video_id')
        if not vid_id or vid_id in seen_ids:
            continue
        
        seen_ids.add(vid_id)
        video_data = get_video_by_id(vid_id)
        
        if video_data:
            video_copy = video_data.copy()
            video_copy['watched_at'] = item.get('timestamp')
            enriched.append(video_copy)
    
    return enriched

# ============ MANUAL SYNC (for testing) ============
if __name__ == "__main__":
    print("Manual Sync Triggered")
    init_db()
    result = sync_youtube_to_db()
    print(f"Result: {result}")
