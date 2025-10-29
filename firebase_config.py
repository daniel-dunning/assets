import os
from dotenv import load_dotenv
import firebase_admin
from firebase_admin import credentials, firestore

# Load environment variables
load_dotenv()

class FirebaseConfig:
    def __init__(self):
        self.credentials_path = os.getenv('FIREBASE_CREDENTIALS_PATH', 'firebase-key.json')
        self.database_url = os.getenv('FIREBASE_DATABASE_URL')
        self.db = None
        self._initialize_firebase()
    
    def _initialize_firebase(self):
        """Initialize Firebase app with service account credentials"""
        try:
            if not firebase_admin._apps:
                # Check if credentials file exists
                if not os.path.exists(self.credentials_path):
                    raise FileNotFoundError(f"Firebase credentials file not found: {self.credentials_path}")
                
                # Initialize Firebase with service account
                cred = credentials.Certificate(self.credentials_path)
                firebase_admin.initialize_app(cred, {
                    'databaseURL': self.database_url
                })
            
            # Get Firestore client
            self.db = firestore.client()
            print("Firebase initialized successfully")
            
        except Exception as e:
            print(f"Error initializing Firebase: {e}")
            raise
    
    def get_db(self):
        """Get Firestore database instance"""
        return self.db

# Global Firebase instance
firebase_config = FirebaseConfig()