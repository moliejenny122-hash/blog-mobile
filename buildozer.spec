[app]

# Titre de l'application
title = Blog Mobile

# Nom du package
package.name = blogmobile

# Domaine du package (inversé)
package.domain = com.monblog

# Répertoire source
source.dir = .

# Extensions à inclure
source.include_exts = py,png,jpg,kv,atlas,json

# Permissions Android
android.permissions = INTERNET,WRITE_EXTERNAL_STORAGE,READ_EXTERNAL_STORAGE,VIBRATE

# Version de l'application
version = 1.0.0

# Requirements Python
requirements = python3,kivy==2.3.0,kivymd==1.1.1,requests,plyer,pillow

# Orientation de l'écran (portrait, landscape, all)
orientation = portrait

# Icône de l'application
# icon.filename = assets/icon.png

# Splashscreen
# presplash.filename = assets/splash.png

# Services Android (pour les notifications en arrière-plan)
# services = NotificationService:./services/notification_service.py

# Android API à utiliser
android.api = 33

# Minimum Android API
android.minapi = 21

# Android NDK version
android.ndk = 25b

# Android SDK version
android.sdk = 33

# Architecture
android.archs = arm64-v8a,armeabi-v7a

# Activer AndroidX
android.enable_androidx = True

# Accepter les licences SDK
android.accept_sdk_license = True

# Logs
log_level = 2

# Avertissements
warn_on_root = 1


[buildozer]

# Répertoire de build
log_level = 2
warn_on_root = 1
