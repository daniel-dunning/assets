from typing import List, Optional
from datetime import datetime
import uuid
from firebase_admin import firestore
from firebase_config import firebase_config
from models import Asset, AssetCreate, AssetUpdate

class AssetService:
    """Service class for managing financial assets in Firebase Firestore"""
    
    def __init__(self):
        self.db = firebase_config.get_db()
        self.collection_name = 'assets'
    
    def create_asset(self, asset_data: AssetCreate) -> Asset:
        """Create a new asset in Firestore"""
        try:
            # Generate unique ID
            asset_id = str(uuid.uuid4())
            current_time = datetime.utcnow()
            
            # Create asset document
            asset_doc = {
                'id': asset_id,
                'name': asset_data.name,
                'type': asset_data.type,
                'value': asset_data.value,
                'created_at': current_time,
                'updated_at': current_time
            }
            
            # Add to Firestore
            doc_ref = self.db.collection(self.collection_name).document(asset_id)
            doc_ref.set(asset_doc)
            
            return Asset(**asset_doc)
            
        except Exception as e:
            raise Exception(f"Error creating asset: {str(e)}")
    
    def get_asset(self, asset_id: str) -> Optional[Asset]:
        """Retrieve a specific asset by ID"""
        try:
            doc_ref = self.db.collection(self.collection_name).document(asset_id)
            doc = doc_ref.get()
            
            if doc.exists:
                return Asset(**doc.to_dict())
            return None
            
        except Exception as e:
            raise Exception(f"Error retrieving asset: {str(e)}")
    
    def get_all_assets(self) -> List[Asset]:
        """Retrieve all assets"""
        try:
            docs = self.db.collection(self.collection_name).stream()
            assets = []
            
            for doc in docs:
                asset_data = doc.to_dict()
                assets.append(Asset(**asset_data))
            
            # Sort by created_at descending
            assets.sort(key=lambda x: x.created_at, reverse=True)
            return assets
            
        except Exception as e:
            raise Exception(f"Error retrieving assets: {str(e)}")
    
    def update_asset(self, asset_id: str, update_data: AssetUpdate) -> Optional[Asset]:
        """Update an existing asset"""
        try:
            doc_ref = self.db.collection(self.collection_name).document(asset_id)
            doc = doc_ref.get()
            
            if not doc.exists:
                return None
            
            # Get current data
            current_data = doc.to_dict()
            
            # Prepare update data (only include fields that are not None)
            update_dict = {}
            if update_data.name is not None:
                update_dict['name'] = update_data.name
            if update_data.type is not None:
                update_dict['type'] = update_data.type
            if update_data.value is not None:
                update_dict['value'] = update_data.value
            
            # Always update the timestamp
            update_dict['updated_at'] = datetime.utcnow()
            
            # Update the document
            doc_ref.update(update_dict)
            
            # Get updated document
            updated_doc = doc_ref.get()
            return Asset(**updated_doc.to_dict())
            
        except Exception as e:
            raise Exception(f"Error updating asset: {str(e)}")
    
    def delete_asset(self, asset_id: str) -> bool:
        """Delete an asset"""
        try:
            doc_ref = self.db.collection(self.collection_name).document(asset_id)
            doc = doc_ref.get()
            
            if not doc.exists:
                return False
            
            doc_ref.delete()
            return True
            
        except Exception as e:
            raise Exception(f"Error deleting asset: {str(e)}")
    
    def get_assets_by_type(self, asset_type: str) -> List[Asset]:
        """Retrieve assets filtered by type"""
        try:
            docs = (self.db.collection(self.collection_name)
                   .where('type', '==', asset_type)
                   .stream())
            
            assets = []
            for doc in docs:
                asset_data = doc.to_dict()
                assets.append(Asset(**asset_data))
            
            # Sort by created_at descending
            assets.sort(key=lambda x: x.created_at, reverse=True)
            return assets
            
        except Exception as e:
            raise Exception(f"Error retrieving assets by type: {str(e)}")
    
    def get_total_value(self) -> float:
        """Calculate total value of all assets"""
        try:
            docs = self.db.collection(self.collection_name).stream()
            total = 0.0
            
            for doc in docs:
                asset_data = doc.to_dict()
                total += asset_data.get('value', 0.0)
            
            return round(total, 2)
            
        except Exception as e:
            raise Exception(f"Error calculating total value: {str(e)}")

# Global service instance
asset_service = AssetService()