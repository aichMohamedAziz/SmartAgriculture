"""
Service de connexion à MongoDB
"""

from pymongo import MongoClient
from pymongo.database import Database
from typing import Optional
import os

class MongoDBService:
    """Service singleton pour gérer la connexion MongoDB"""
    
    _instance: Optional['MongoDBService'] = None
    _client: Optional[MongoClient] = None
    _db: Optional[Database] = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(MongoDBService, cls).__new__(cls)
        return cls._instance
    
    def connect(self, uri: str = None, db_name: str = None):
        """Établir la connexion à MongoDB"""
        if self._client is None:
            uri = uri or os.getenv('MONGODB_URI')
            db_name = db_name or os.getenv('MONGODB_DB_NAME', 'agriculture')
            
            try:
                self._client = MongoClient(uri)
                self._db = self._client[db_name]
                # Test de connexion
                self._client.admin.command('ping')
                print(f"✓ Connecté à MongoDB: {db_name}")
            except Exception as e:
                print(f"✗ Erreur de connexion MongoDB: {e}")
                raise
        
        return self._db
    
    def get_database(self) -> Database:
        """Obtenir l'instance de la base de données"""
        if self._db is None:
            self.connect()
        return self._db
    
    def get_collection(self, collection_name: str):
        """Obtenir une collection spécifique"""
        db = self.get_database()
        return db[collection_name]
    
    def close(self):
        """Fermer la connexion"""
        if self._client:
            self._client.close()
            self._client = None
            self._db = None
            print("✓ Connexion MongoDB fermée")


# Instance singleton
mongodb_service = MongoDBService()


def get_db():
    """Helper pour obtenir la base de données"""
    return mongodb_service.get_database()


def get_collection(name: str):
    """Helper pour obtenir une collection"""
    return mongodb_service.get_collection(name)
