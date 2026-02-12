# 🔧 Configuration Django pour l'Application Mobile

Ce guide explique comment configurer votre projet Django pour qu'il fonctionne avec l'application mobile Kivy.

## 📋 Modifications requises

### 1. Installation des packages nécessaires

```bash
pip install djangorestframework-simplejwt django-cors-headers
```

Ajoutez-les à votre `requirements.txt` :

```
djangorestframework-simplejwt==5.3.1
django-cors-headers==4.3.1
```

### 2. Configuration de settings.py

Modifiez votre fichier `votre_projet/settings.py` :

```python
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    
    # Django REST Framework
    'rest_framework',
    
    # CORS Headers (AJOUTER)
    'corsheaders',
    
    # Vos apps
    'apps.articles',
    'apps.users',
    # ... autres apps
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    
    # CORS Middleware (AJOUTER EN PREMIER)
    'corsheaders.middleware.CorsMiddleware',
    
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

# Configuration REST Framework
REST_FRAMEWORK = {
    'DEFAULT_AUTHENTICATION_CLASSES': (
        'rest_framework_simplejwt.authentication.JWTAuthentication',
        'rest_framework.authentication.SessionAuthentication',
    ),
    'DEFAULT_PERMISSION_CLASSES': [
        'rest_framework.permissions.IsAuthenticatedOrReadOnly',
    ],
    'DEFAULT_PAGINATION_CLASS': 'rest_framework.pagination.PageNumberPagination',
    'PAGE_SIZE': 10,
}

# Configuration JWT
from datetime import timedelta

SIMPLE_JWT = {
    'ACCESS_TOKEN_LIFETIME': timedelta(days=1),
    'REFRESH_TOKEN_LIFETIME': timedelta(days=7),
    'ROTATE_REFRESH_TOKENS': False,
    'BLACKLIST_AFTER_ROTATION': True,
    'UPDATE_LAST_LOGIN': True,
    
    'ALGORITHM': 'HS256',
    'SIGNING_KEY': SECRET_KEY,
    'VERIFYING_KEY': None,
    'AUDIENCE': None,
    'ISSUER': None,
    
    'AUTH_HEADER_TYPES': ('Bearer',),
    'AUTH_HEADER_NAME': 'HTTP_AUTHORIZATION',
    'USER_ID_FIELD': 'id',
    'USER_ID_CLAIM': 'user_id',
}

# Configuration CORS
# En développement - autoriser toutes les origines
CORS_ALLOW_ALL_ORIGINS = True  # ATTENTION: À changer en production !

# En production - spécifier les origines autorisées
# CORS_ALLOWED_ORIGINS = [
#     "https://votre-domaine.com",
#     "https://www.votre-domaine.com",
# ]

CORS_ALLOW_CREDENTIALS = True

CORS_ALLOW_METHODS = [
    'DELETE',
    'GET',
    'OPTIONS',
    'PATCH',
    'POST',
    'PUT',
]

CORS_ALLOW_HEADERS = [
    'accept',
    'accept-encoding',
    'authorization',
    'content-type',
    'dnt',
    'origin',
    'user-agent',
    'x-csrftoken',
    'x-requested-with',
]
```

### 3. Configuration des URLs principales

Modifiez votre fichier `votre_projet/urls.py` :

```python
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

# Import pour JWT
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
    TokenVerifyView,
)

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # JWT Authentication endpoints
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('api/token/verify/', TokenVerifyView.as_view(), name='token_verify'),
    
    # Apps URLs
    path('', include('apps.articles.urls')),
    
    # Autres URLs...
]

# Servir les fichiers media en développement
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
```

### 4. Modifications dans apps/articles/views.py

Assurez-vous que vos ViewSets sont correctement configurés pour l'API :

```python
from rest_framework import viewsets, permissions, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend

class ArticleViewSet(viewsets.ModelViewSet):
    """ViewSet pour les articles"""
    
    queryset = Article.objects.filter(status='published').order_by('-published_at')
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['category', 'status']
    search_fields = ['title', 'content', 'excerpt']
    ordering_fields = ['published_at', 'created_at', 'views_count', 'likes_count']
    lookup_field = 'slug'
    
    def get_serializer_class(self):
        if self.action == 'list':
            return ArticleListSerializer
        elif self.action in ['create', 'update', 'partial_update']:
            return ArticleCreateUpdateSerializer
        return ArticleDetailSerializer
    
    def perform_create(self, serializer):
        serializer.save(author=self.request.user)
    
    @action(detail=True, methods=['post'])
    def like(self, request, slug=None):
        """Liker un article"""
        article = self.get_object()
        # Implémenter la logique de like
        return Response({'status': 'liked'})
    
    @action(detail=True, methods=['delete'])
    def unlike(self, request, slug=None):
        """Unliker un article"""
        article = self.get_object()
        # Implémenter la logique de unlike
        return Response({'status': 'unliked'})


class CategoryViewSet(viewsets.ReadOnlyModelViewSet):
    """ViewSet pour les catégories (lecture seule)"""
    
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [permissions.AllowAny]
    lookup_field = 'slug'


class TagViewSet(viewsets.ReadOnlyModelViewSet):
    """ViewSet pour les tags (lecture seule)"""
    
    queryset = Tag.objects.all()
    serializer_class = TagSerializer
    permission_classes = [permissions.AllowAny]
    lookup_field = 'slug'
```

### 5. Créer un serializer personnalisé pour JWT (OPTIONNEL)

Si vous voulez retourner plus d'informations lors de la connexion, créez `apps/users/jwt_serializers.py` :

```python
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from .serializers import UserListSerializer

class CustomTokenObtainPairSerializer(TokenObtainPairSerializer):
    """Serializer JWT personnalisé avec infos utilisateur"""
    
    def validate(self, attrs):
        data = super().validate(attrs)
        
        # Ajouter les informations de l'utilisateur
        user_data = UserListSerializer(self.user).data
        data['user'] = user_data
        
        return data
```

Puis dans `urls.py` :

```python
from apps.users.jwt_serializers import CustomTokenObtainPairSerializer
from rest_framework_simplejwt.views import TokenObtainPairView

class CustomTokenObtainPairView(TokenObtainPairView):
    serializer_class = CustomTokenObtainPairSerializer

urlpatterns = [
    # Remplacer la vue JWT par défaut
    path('api/token/', CustomTokenObtainPairView.as_view(), name='token_obtain_pair'),
    # ...
]
```

### 6. Configurer les Media Files

Dans `settings.py`, assurez-vous que MEDIA est bien configuré :

```python
import os

MEDIA_URL = '/media/'
MEDIA_ROOT = os.path.join(BASE_DIR, 'media')
```

Et dans `urls.py` (déjà fait à l'étape 3) :

```python
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
```

## 🧪 Tester l'API

### 1. Obtenir un token JWT

```bash
curl -X POST http://localhost:8000/api/token/ \
  -H "Content-Type: application/json" \
  -d '{"username": "votre_username", "password": "votre_password"}'
```

Réponse attendue :

```json
{
  "access": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "refresh": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "user": {
    "id": 1,
    "username": "john",
    "email": "john@example.com",
    ...
  }
}
```

### 2. Utiliser le token pour accéder aux articles

```bash
curl -X GET http://localhost:8000/api/articles-api/ \
  -H "Authorization: Bearer eyJ0eXAiOiJKV1QiLCJhbGc..."
```

### 3. Tester depuis le navigateur

Installez une extension REST client (comme RESTer ou Insomnia) et testez :

- GET `/api/articles-api/` - Liste des articles
- GET `/api/articles-api/mon-article/` - Détail d'un article
- POST `/api/token/` - Connexion
- GET `/api/categories-api/` - Liste des catégories
- GET `/api/tags-api/` - Liste des tags

## 🔒 Sécurité en Production

Avant de déployer en production :

1. **Désactiver CORS_ALLOW_ALL_ORIGINS** :

```python
CORS_ALLOW_ALL_ORIGINS = False
CORS_ALLOWED_ORIGINS = [
    "https://votre-app.com",
]
```

2. **Utiliser HTTPS** :

```python
SECURE_SSL_REDIRECT = True
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
```

3. **Définir les hôtes autorisés** :

```python
ALLOWED_HOSTS = ['votre-domaine.com', 'www.votre-domaine.com']
```

4. **Changer la clé secrète** :

```python
SECRET_KEY = 'votre-nouvelle-cle-secrete-tres-longue'
```

## 📊 Endpoints API disponibles

### Authentification

- `POST /api/token/` - Obtenir un token (login)
- `POST /api/token/refresh/` - Rafraîchir un token
- `POST /api/token/verify/` - Vérifier un token

### Articles

- `GET /api/articles-api/` - Liste des articles
- `GET /api/articles-api/{slug}/` - Détail d'un article
- `POST /api/articles-api/` - Créer un article (auth requise)
- `PUT /api/articles-api/{slug}/` - Modifier un article (auth requise)
- `DELETE /api/articles-api/{slug}/` - Supprimer un article (auth requise)

### Catégories

- `GET /api/categories-api/` - Liste des catégories
- `GET /api/categories-api/{slug}/` - Détail d'une catégorie

### Tags

- `GET /api/tags-api/` - Liste des tags
- `GET /api/tags-api/{slug}/` - Détail d'un tag

### Commentaires

- `POST /article/{slug}/comment/` - Créer un commentaire

## ✅ Checklist finale

Avant de lancer l'app mobile, vérifiez :

- [ ] djangorestframework-simplejwt est installé
- [ ] django-cors-headers est installé
- [ ] CORS est configuré dans MIDDLEWARE
- [ ] REST_FRAMEWORK est configuré avec JWT
- [ ] Les URLs JWT sont ajoutées
- [ ] Les ViewSets sont correctement configurés
- [ ] Le serveur Django démarre sans erreur
- [ ] Les endpoints API répondent correctement
- [ ] Les images/media sont servies en développement

## 🚀 Lancer le serveur

```bash
python manage.py runserver 0.0.0.0:8000
```

Votre API sera accessible à :
- Desktop : `http://127.0.0.1:8000`
- Mobile (même réseau) : `http://VOTRE_IP_LOCALE:8000`

Pour trouver votre IP locale :
- Linux/Mac : `ifconfig` ou `hostname -I`
- Windows : `ipconfig`

Maintenant vous pouvez lancer l'application mobile Kivy ! 🎉
