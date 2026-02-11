from data import VIDEO_DATA
import firebase_admin
from firebase_admin import credentials, firestore
import os

KEY_PATH = "serviceAccountKey.json"

def seed_database():
    if not os.path.exists(KEY_PATH):
        print(f"Error: {KEY_PATH} not found. Please download your service account key from Firebase Console and place it in the backend folder.")
        return

    if not firebase_admin._apps:
        cred = credentials.Certificate(KEY_PATH)
        firebase_admin.initialize_app(cred)

    db = firestore.client()
    collection = db.collection('videos')

    try:
        print(f"Seeding {len(VIDEO_DATA)} videos to Firestore...")
        
        for video in VIDEO_DATA:
            doc_ref = collection.document(video['id'])
            doc_ref.set(video)
            print(f"Added video: {video['title']}")

        print("Database seeding complete!")
    except Exception as e:
        error_msg = str(e)
        if "API has not been used" in error_msg or "ServiceUnavailable" in error_msg:
            print("\n" + "="*60)
            print("ERROR: FIRESTORE API NOT ENABLED")
            print("="*60)
            print("To fix this, you must enable the Firestore API in Google Cloud Console.")
            print(f"Project ID: {os.environ.get('GOOGLE_CLOUD_PROJECT', 'data-12bf5')}")
            print("Link: https://console.developers.google.com/apis/api/firestore.googleapis.com/overview?project=data-12bf5")
            print("="*60 + "\n")
        elif "database (default) does not exist" in error_msg:
            print("\n" + "="*60)
            print("ERROR: DATABASE NOT CREATED")
            print("="*60)
            print("You have the Project, but you haven't created the Firestore Database instance yet.")
            print("1. Go to: https://console.firebase.google.com/project/data-12bf5/firestore")
            print("2. Click 'Create Database'")
            print("3. Select 'Start in Test Mode' (for easy setup) and choose a location (e.g., nam5/us-central1).")
            print("="*60 + "\n")
        else:
            print(f"An error occurred: {e}")

if __name__ == "__main__":
    seed_database()
