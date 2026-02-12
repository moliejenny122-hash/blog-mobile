"""
Service de stockage local pour les données hors-ligne
Emplacement: kivy_blog_app/services/storage_service.py
"""

import json
import os
from kivy.logger import Logger
from datetime import datetime
from kivy.utils import platform


class StorageService:
    """Service pour gérer le stockage local des données"""
    
    def __init__(self):
        # Définir le répertoire de stockage
        self.storage_dir = self._get_storage_directory()
        self._ensure_directory_exists()
        
        # Fichiers de données
        self.auth_file = os.path.join(self.storage_dir, 'auth.json')
        self.articles_file = os.path.join(self.storage_dir, 'articles.json')
        self.settings_file = os.path.join(self.storage_dir, 'settings.json')
        self.cache_file = os.path.join(self.storage_dir, 'cache.json')
    
    def _get_storage_directory(self):
        """Obtenir le répertoire de stockage approprié selon la plateforme"""
        try:
            if platform == 'android':
                from android.storage import app_storage_path
                return app_storage_path()

            elif platform == 'ios':
                return os.path.expanduser('~/Documents')

            else:
                # Desktop (Linux, Windows, Mac)
                return os.path.join(os.path.expanduser('~'), '.kivy_blog_app')

        except Exception as e:
            Logger.warning(f"Storage: Impossible de déterminer la plateforme - {e}")
            return os.path.join(os.path.expanduser('~'), '.kivy_blog_app')
    
    def _ensure_directory_exists(self):
        """Créer le répertoire de stockage s'il n'existe pas"""
        if not os.path.exists(self.storage_dir):
            os.makedirs(self.storage_dir)
            Logger.info(f"Storage: Répertoire créé - {self.storage_dir}")
    
    def _read_json_file(self, filepath):
        """Lire un fichier JSON"""
        try:
            if os.path.exists(filepath):
                with open(filepath, 'r', encoding='utf-8') as f:
                    return json.load(f)
        except Exception as e:
            Logger.error(f"Storage: Erreur lecture {filepath} - {e}")
        return {}
    
    def _write_json_file(self, filepath, data):
        """Écrire dans un fichier JSON"""
        try:
            with open(filepath, 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
            return True
        except Exception as e:
            Logger.error(f"Storage: Erreur écriture {filepath} - {e}")
            return False
    
    # ========== AUTHENTIFICATION ==========
    
    def save_auth_data(self, auth_data):
        return self._write_json_file(self.auth_file, auth_data)
    
    def get_auth_data(self):
        return self._read_json_file(self.auth_file)
    
    def clear_auth_data(self):
        if os.path.exists(self.auth_file):
            try:
                os.remove(self.auth_file)
                return True
            except Exception as e:
                Logger.error(f"Storage: Erreur suppression auth - {e}")
        return False
    
    # ========== ARTICLES HORS-LIGNE ==========
    
    def save_articles(self, articles):
        data = {
            'articles': articles,
            'last_updated': datetime.now().isoformat()
        }
        return self._write_json_file(self.articles_file, data)
    
    def get_saved_articles(self):
        data = self._read_json_file(self.articles_file)
        return data.get('articles', [])
    
    def save_article_detail(self, article_slug, article_data):
        cache = self._read_json_file(self.cache_file)
        
        if 'articles' not in cache:
            cache['articles'] = {}
        
        cache['articles'][article_slug] = {
            'data': article_data,
            'saved_at': datetime.now().isoformat()
        }
        
        return self._write_json_file(self.cache_file, cache)
    
    def get_article_detail(self, article_slug):
        cache = self._read_json_file(self.cache_file)
        
        if 'articles' in cache and article_slug in cache['articles']:
            return cache['articles'][article_slug]['data']
        
        return None
    
    def clear_offline_data(self):
        try:
            for filepath in [self.articles_file, self.cache_file]:
                if os.path.exists(filepath):
                    os.remove(filepath)
            Logger.info("Storage: Données hors-ligne supprimées")
            return True
        except Exception as e:
            Logger.error(f"Storage: Erreur suppression données - {e}")
            return False
    
    # ========== PARAMÈTRES ==========
    
    def save_setting(self, key, value):
        settings = self._read_json_file(self.settings_file)
        settings[key] = value
        return self._write_json_file(self.settings_file, settings)
    
    def get_setting(self, key, default=None):
        settings = self._read_json_file(self.settings_file)
        return settings.get(key, default)
    
    def get_all_settings(self):
        return self._read_json_file(self.settings_file)
    
    def save_all_settings(self, settings):
        return self._write_json_file(self.settings_file, settings)
    
    # ========== CACHE GÉNÉRAL ==========
    
    def set_cache(self, key, value, ttl=None):
        cache = self._read_json_file(self.cache_file)
        
        cache[key] = {
            'value': value,
            'cached_at': datetime.now().isoformat(),
            'ttl': ttl
        }
        
        return self._write_json_file(self.cache_file, cache)
    
    def get_cache(self, key):
        cache = self._read_json_file(self.cache_file)
        
        if key in cache:
            cached_item = cache[key]
            
            if cached_item.get('ttl'):
                cached_time = datetime.fromisoformat(cached_item['cached_at'])
                now = datetime.now()
                elapsed = (now - cached_time).total_seconds()
                
                if elapsed > cached_item['ttl']:
                    return None
            
            return cached_item['value']
        
        return None
    
    def clear_cache(self):
        return self._write_json_file(self.cache_file, {})
    
    # ========== UTILITAIRES ==========
    
    def get_storage_size(self):
        total_size = 0
        
        for filename in os.listdir(self.storage_dir):
            filepath = os.path.join(self.storage_dir, filename)
            if os.path.isfile(filepath):
                total_size += os.path.getsize(filepath)
        
        return total_size
    
    def format_storage_size(self):
        size = self.get_storage_size()
        
        for unit in ['o', 'Ko', 'Mo', 'Go']:
            if size < 1024.0:
                return f"{size:.1f} {unit}"
            size /= 1024.0
        
        return f"{size:.1f} To"
