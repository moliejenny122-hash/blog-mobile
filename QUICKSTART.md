# 🚀 GUIDE DE DÉMARRAGE RAPIDE

## 📥 Installation en 5 minutes

### Étape 1 : Extraire le projet

```bash
unzip kivy_blog_app.zip
cd kivy_blog_app
```

### Étape 2 : Créer le dossier assets

```bash
mkdir assets
```

Ajoutez 4 images dans `assets/` :
- `icon.png` (icône de l'app)
- `splash.png` (écran de démarrage)
- `placeholder.png` (image par défaut)
- `default_avatar.png` (avatar par défaut)

Vous pouvez utiliser des images temporaires pour commencer !

### Étape 3 : Installer les dépendances Python

```bash
pip install -r requirements.txt
```

### Étape 4 : Configurer Django

#### A. Installer les packages Django

Dans votre projet Django :

```bash
pip install djangorestframework-simplejwt django-cors-headers
```

#### B. Modifier settings.py

Ajoutez dans `INSTALLED_APPS` :
```python
'corsheaders',
```

Ajoutez dans `MIDDLEWARE` (EN PREMIER) :
```python
'corsheaders.middleware.CorsMiddleware',
```

Ajoutez à la fin de `settings.py` :
```python
# CORS
CORS_ALLOW_ALL_ORIGINS = True  # Pour développement

# REST Framework
REST_FRAMEWORK = {
    'DEFAULT_AUTHENTICATION_CLASSES': (
        'rest_framework_simplejwt.authentication.JWTAuthentication',
    ),
}

# JWT
from datetime import timedelta
SIMPLE_JWT = {
    'ACCESS_TOKEN_LIFETIME': timedelta(days=1),
    'REFRESH_TOKEN_LIFETIME': timedelta(days=7),
}
```

#### C. Modifier urls.py

Ajoutez dans votre `urls.py` principal :

```python
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

urlpatterns = [
    # ...
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    # ...
]
```

### Étape 5 : Lancer Django

```bash
python manage.py runserver 0.0.0.0:8000
```

### Étape 6 : Lancer l'application Kivy

Dans un autre terminal :

```bash
cd kivy_blog_app
python main.py
```

## 🎉 C'est tout !

L'application devrait se lancer et vous pourrez :

1. **Vous connecter** avec vos identifiants Django
2. **Voir les articles** publiés
3. **Lire les articles** et leurs commentaires
4. **Poster des commentaires**
5. **Sauvegarder des articles** pour lecture hors-ligne

## 📱 Pour compiler en Android

```bash
# Installer buildozer (Linux/Mac/WSL)
pip install buildozer

# Compiler l'APK
buildozer android debug

# L'APK sera dans bin/
```

## ⚠️ Problèmes courants

### "Module not found: corsheaders"
→ Installez : `pip install django-cors-headers`

### "Impossible de se connecter au serveur"
→ Vérifiez que Django tourne sur `0.0.0.0:8000`
→ Dans l'app, allez dans Paramètres et changez l'URL

### "Les articles ne s'affichent pas"
→ Vérifiez que vous avez des articles avec `status='published'`
→ Consultez les logs Django et Kivy

### "No module named 'plyer'"
→ Installez : `pip install plyer`

## 📚 Documentation complète

- `README.md` - Documentation complète
- `DJANGO_SETUP.md` - Configuration Django détaillée
- `STRUCTURE.md` - Structure du projet

## 🎯 Fichiers importants

```
kivy_blog_app/
├── main.py                      # ⭐ Point d'entrée
├── screens/                     # 📱 Tous les écrans
│   ├── login_screen.py
│   ├── home_screen.py
│   ├── article_detail_screen.py
│   ├── profile_screen.py
│   └── settings_screen.py
├── services/                    # 🔧 Services
│   ├── api_service.py          # Communication Django
│   ├── storage_service.py      # Stockage local
│   └── notification_service.py # Notifications
└── assets/                      # 🖼️ Images (à créer)
```

## 🔗 Endpoints Django requis

Vérifiez que ces URLs fonctionnent :

- `POST /api/token/` → Connexion
- `GET /api/articles-api/` → Liste articles
- `GET /api/articles-api/{slug}/` → Détail article
- `POST /article/{slug}/comment/` → Créer commentaire
- `GET /api/categories-api/` → Catégories
- `GET /api/tags-api/` → Tags

Testez avec curl :
```bash
curl http://localhost:8000/api/articles-api/
```

## ✅ Checklist avant de commencer

- [ ] Python 3.8+ installé
- [ ] Django projet qui fonctionne
- [ ] Fichiers extraits de `kivy_blog_app.zip`
- [ ] Dossier `assets/` créé
- [ ] `requirements.txt` installé
- [ ] Django configuré (CORS, JWT)
- [ ] Django en cours d'exécution

Bon développement ! 🚀
