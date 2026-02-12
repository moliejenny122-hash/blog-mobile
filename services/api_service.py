"""
Service API pour communiquer avec le backend Django
Emplacement: kivy_blog_app/services/api_service.py
"""

import requests
import json
from kivy.logger import Logger
from kivy.clock import Clock
from threading import Thread


class APIService:
    """Service pour gérer les appels API vers Django"""
    
    def __init__(self, base_url):
        self.base_url = base_url.rstrip('/')
        self.auth_token = None
        self.session = requests.Session()
        
    def set_auth_token(self, token):
        """Définir le token d'authentification"""
        self.auth_token = token
        if token:
            self.session.headers.update({
                'Authorization': f'Bearer {token}'
            })
        else:
            self.session.headers.pop('Authorization', None)
    
    def _make_request(self, method, endpoint, success_callback, error_callback, 
                      data=None, params=None, files=None):
        """Effectue une requête HTTP asynchrone"""
        
        def request_thread():
            try:
                url = f"{self.base_url}{endpoint}"
                Logger.info(f"API: {method} {url}")
                
                kwargs = {
                    'timeout': 30
                }
                
                if params:
                    kwargs['params'] = params
                
                if data and not files:
                    kwargs['json'] = data
                    
                if files:
                    kwargs['data'] = data
                    kwargs['files'] = files
                
                response = self.session.request(method, url, **kwargs)
                
                # Vérifier le statut
                if response.status_code >= 200 and response.status_code < 300:
                    try:
                        result = response.json()
                        Clock.schedule_once(lambda dt: success_callback(result), 0)
                    except json.JSONDecodeError:
                        Clock.schedule_once(lambda dt: success_callback({}), 0)
                else:
                    error_msg = f"Erreur {response.status_code}"
                    try:
                        error_data = response.json()
                        error_msg = error_data.get('detail', str(error_data))
                    except:
                        error_msg = response.text or error_msg
                    
                    Clock.schedule_once(lambda dt: error_callback(error_msg), 0)
                    
            except requests.exceptions.ConnectionError:
                error_msg = "Impossible de se connecter au serveur"
                Logger.error(f"API: {error_msg}")
                Clock.schedule_once(lambda dt: error_callback(error_msg), 0)
                
            except requests.exceptions.Timeout:
                error_msg = "Délai d'attente dépassé"
                Logger.error(f"API: {error_msg}")
                Clock.schedule_once(lambda dt: error_callback(error_msg), 0)
                
            except Exception as e:
                error_msg = str(e)
                Logger.error(f"API: Erreur inattendue - {error_msg}")
                Clock.schedule_once(lambda dt: error_callback(error_msg), 0)
        
        # Lancer la requête dans un thread séparé
        thread = Thread(target=request_thread)
        thread.daemon = True
        thread.start()
    
    # ========== AUTHENTIFICATION ==========
    
    def login(self, username, password, success_callback, error_callback):
        """Connexion utilisateur"""
        data = {
            'username': username,
            'password': password
        }
        self._make_request('POST', '/api/token/', success_callback, error_callback, data=data)
    
    def register(self, user_data, success_callback, error_callback):
        """Inscription utilisateur"""
        self._make_request('POST', '/api/users/register/', success_callback, error_callback, data=user_data)
    
    # ========== ARTICLES ==========
    
    def get_articles(self, page=1, success_callback=None, error_callback=None):
        """Récupérer la liste des articles"""
        params = {'page': page, 'status': 'published'}
        self._make_request('GET', '/api/articles-api/', success_callback, error_callback, params=params)
    
    def get_article_detail(self, slug, success_callback, error_callback):
        """Récupérer les détails d'un article"""
        self._make_request('GET', f'/api/articles-api/{slug}/', success_callback, error_callback)
    
    def search_articles(self, query, success_callback, error_callback):
        """Rechercher des articles"""
        params = {'search': query}
        self._make_request('GET', '/api/articles-api/', success_callback, error_callback, params=params)
    
    # ========== COMMENTAIRES ==========
    
    def get_comments(self, article_id, success_callback, error_callback):
        """Récupérer les commentaires d'un article"""
        params = {'article': article_id}
        self._make_request('GET', '/api/comments/', success_callback, error_callback, params=params)
    
    def create_comment(self, article_slug, content, parent_id=None, success_callback=None, error_callback=None):
        """Créer un commentaire"""
        data = {
            'content': content
        }
        if parent_id:
            data['parent'] = parent_id
            
        self._make_request('POST', f'/article/{article_slug}/comment/', 
                          success_callback, error_callback, data=data)
    
    def delete_comment(self, comment_id, success_callback, error_callback):
        """Supprimer un commentaire"""
        self._make_request('DELETE', f'/api/comments/{comment_id}/', 
                          success_callback, error_callback)
    
    # ========== CATÉGORIES & TAGS ==========
    
    def get_categories(self, success_callback, error_callback):
        """Récupérer les catégories"""
        self._make_request('GET', '/api/categories-api/', success_callback, error_callback)
    
    def get_tags(self, success_callback, error_callback):
        """Récupérer les tags"""
        self._make_request('GET', '/api/tags-api/', success_callback, error_callback)
    
    # ========== PROFIL UTILISATEUR ==========
    
    def get_user_profile(self, username, success_callback, error_callback):
        """Récupérer le profil d'un utilisateur"""
        self._make_request('GET', f'/api/users/{username}/', success_callback, error_callback)
    
    def update_profile(self, user_data, success_callback, error_callback):
        """Mettre à jour le profil"""
        self._make_request('PATCH', '/api/users/me/', success_callback, error_callback, data=user_data)
    
    # ========== INTERACTIONS ==========
    
    def like_article(self, article_id, success_callback, error_callback):
        """Liker un article"""
        self._make_request('POST', f'/api/articles/{article_id}/like/', 
                          success_callback, error_callback)
    
    def unlike_article(self, article_id, success_callback, error_callback):
        """Unliker un article"""
        self._make_request('DELETE', f'/api/articles/{article_id}/unlike/', 
                          success_callback, error_callback)
