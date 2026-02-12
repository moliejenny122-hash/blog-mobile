# Application Mobile Kivy pour Blog Django

Application mobile développée avec Kivy pour se connecter à votre blog Django.

## 📋 Fonctionnalités

- ✅ Connexion utilisateur
- ✅ Lecture d'articles
- ✅ Commentaires sur les articles
- ✅ Notifications push avec Plyer
- ✅ Mode hors-ligne (lecture d'articles sauvegardés)
- ✅ Profil utilisateur
- ✅ Paramètres de l'application

## 📂 Structure du projet

```
kivy_blog_app/
│
├── main.py                          # Point d'entrée de l'application
│
├── screens/                         # Écrans de l'application
│   ├── __init__.py
│   ├── login_screen.py             # Écran de connexion
│   ├── home_screen.py              # Liste des articles
│   ├── article_detail_screen.py    # Détail d'un article + commentaires
│   ├── profile_screen.py           # Profil utilisateur
│   └── settings_screen.py          # Paramètres
│
├── services/                        # Services métier
│   ├── __init__.py
│   ├── api_service.py              # Communication avec Django
│   ├── storage_service.py          # Stockage local
│   └── notification_service.py     # Notifications
│
├── assets/                          # Ressources (à créer)
│   ├── icon.png                    # Icône de l'app
│   ├── splash.png                  # Écran de démarrage
│   ├── placeholder.png             # Image par défaut
│   └── default_avatar.png          # Avatar par défaut
│
├── requirements.txt                 # Dépendances Python
├── buildozer.spec                  # Configuration pour Android
└── README.md                       # Ce fichier
```

## 🚀 Installation

### 1. Prérequis

```bash
# Python 3.8 ou supérieur
python --version

# pip à jour
pip install --upgrade pip
```

### 2. Cloner ou télécharger le projet

Téléchargez tous les fichiers dans un dossier nommé `kivy_blog_app/`

### 3. Installer les dépendances

```bash
cd kivy_blog_app
pip install -r requirements.txt
```

### 4. Créer le dossier assets

```bash
mkdir assets
```

Ajoutez des images par défaut dans le dossier `assets/` :
- `icon.png` - Icône de l'app (512x512 px recommandé)
- `splash.png` - Écran de démarrage (1920x1080 px recommandé)
- `placeholder.png` - Image par défaut pour les articles
- `default_avatar.png` - Avatar par défaut

## ⚙️ Configuration Django

### 1. Activer CORS dans Django

Installez django-cors-headers :

```bash
pip install django-cors-headers
```

Dans `settings.py` :

```python
INSTALLED_APPS = [
    # ...
    'corsheaders',
]

MIDDLEWARE = [
    'corsheaders.middleware.CorsMiddleware',
    # ... autres middleware
]

# Permettre les requêtes depuis l'application mobile
CORS_ALLOWED_ORIGINS = [
    "http://localhost:8000",
    "http://127.0.0.1:8000",
]

# En développement, vous pouvez autoriser toutes les origines
CORS_ALLOW_ALL_ORIGINS = True  # À utiliser UNIQUEMENT en dev !
```

### 2. Configurer l'authentification JWT

Installez djangorestframework-simplejwt :

```bash
pip install djangorestframework-simplejwt
```

Dans `settings.py` :

```python
REST_FRAMEWORK = {
    'DEFAULT_AUTHENTICATION_CLASSES': (
        'rest_framework_simplejwt.authentication.JWTAuthentication',
    ),
}

from datetime import timedelta

SIMPLE_JWT = {
    'ACCESS_TOKEN_LIFETIME': timedelta(days=1),
    'REFRESH_TOKEN_LIFETIME': timedelta(days=7),
}
```

Dans votre `urls.py` principal :

```python
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

urlpatterns = [
    # ...
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
]
```

### 3. Vérifier les endpoints API

Assurez-vous que ces endpoints sont accessibles :

- `POST /api/token/` - Connexion (retourne access + refresh token)
- `GET /api/articles-api/` - Liste des articles
- `GET /api/articles-api/{slug}/` - Détail d'un article
- `POST /article/{slug}/comment/` - Créer un commentaire
- `GET /api/tags-api/` - Liste des tags
- `GET /api/categories-api/` - Liste des catégories

## 🏃 Lancer l'application

### Mode développement (Desktop)

```bash
cd kivy_blog_app
python main.py
```

### Configuration de l'URL du serveur

Par défaut, l'app se connecte à `http://127.0.0.1:8000`.

Pour changer cela :
1. Lancez l'application
2. Allez dans Paramètres (⚙)
3. Modifiez l'URL du serveur
4. Cliquez sur "Sauvegarder"

Ou modifiez directement dans `services/api_service.py` la valeur par défaut.

## 📱 Compiler pour Android

### 1. Installer Buildozer (Linux/Mac uniquement)

```bash
pip install buildozer
```

Pour Windows, utilisez WSL (Windows Subsystem for Linux).

### 2. Installer les dépendances système (Ubuntu/Debian)

```bash
sudo apt update
sudo apt install -y git zip unzip openjdk-17-jdk python3-pip autoconf libtool pkg-config zlib1g-dev libncurses5-dev libncursesw5-dev libtinfo5 cmake libffi-dev libssl-dev
```

### 3. Build Android

```bash
cd kivy_blog_app
buildozer android debug
```

La première compilation prend 30-60 minutes car elle télécharge le SDK Android et compile les dépendances.

L'APK sera généré dans `bin/blogmobile-1.0.0-arm64-v8a-debug.apk`

### 4. Installer l'APK sur un téléphone

```bash
buildozer android deploy run
```

Ou transférez manuellement le fichier APK et installez-le.

## 🧪 Tests

### Tester avec le serveur Django local

1. Lancez votre serveur Django :
   ```bash
   python manage.py runserver 0.0.0.0:8000
   ```

2. Trouvez l'adresse IP de votre ordinateur :
   - Linux/Mac : `ifconfig` ou `ip addr`
   - Windows : `ipconfig`
   - Exemple : `192.168.1.100`

3. Dans l'app Kivy, changez l'URL du serveur vers :
   ```
   http://192.168.1.100:8000
   ```

4. Connectez-vous avec vos identifiants Django

## 🔔 Notifications

Les notifications utilisent Plyer. Elles fonctionnent sur :
- ✅ Android
- ✅ iOS  
- ✅ Linux
- ✅ macOS
- ✅ Windows

Sur Android, assurez-vous d'avoir la permission `VIBRATE` dans `buildozer.spec`.

## 📦 Mode hors-ligne

L'application sauvegarde automatiquement :
- Les articles consultés (cache)
- Les articles synchronisés manuellement

Pour synchroniser des articles pour une lecture hors-ligne :
1. Allez sur l'écran d'accueil
2. Cliquez sur "⬇ Sauvegarder pour lecture hors-ligne"

Les données sont stockées dans :
- Desktop : `~/.kivy_blog_app/`
- Android : Stockage interne de l'app

## 🐛 Dépannage

### "Impossible de se connecter au serveur"

1. Vérifiez que Django est bien lancé
2. Vérifiez l'URL dans les paramètres
3. Désactivez temporairement le firewall
4. Sur Android, utilisez l'IP locale (pas 127.0.0.1)

### "Erreur CORS"

Assurez-vous d'avoir configuré `django-cors-headers` dans Django.

### "Les images ne s'affichent pas"

Vérifiez que `MEDIA_URL` et `MEDIA_ROOT` sont bien configurés dans Django et que les images sont servies correctement.

### Build Android échoue

1. Supprimez le dossier `.buildozer/` et `bin/`
2. Relancez `buildozer android clean`
3. Puis `buildozer android debug`

## 📝 Licence

Ce projet est fourni tel quel pour votre usage personnel.

## 🤝 Contribution

Ce code est généré pour votre projet spécifique. N'hésitez pas à le modifier selon vos besoins !

## 📞 Support

En cas de problème avec l'intégration Django, vérifiez :
1. Les endpoints API correspondent bien
2. L'authentification JWT est configurée
3. CORS est activé
4. Les permissions sont correctes
