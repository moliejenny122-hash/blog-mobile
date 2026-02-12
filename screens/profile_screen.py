"""
Écran de profil utilisateur
Emplacement: kivy_blog_app/screens/profile_screen.py
"""

from kivy.uix.screenmanager import Screen
from kivy.app import App
from kivy.properties import StringProperty
from kivy.lang import Builder

Builder.load_string('''
<ProfileScreen>:
    name: 'profile'
    
    BoxLayout:
        orientation: 'vertical'
        
        # Barre de navigation
        BoxLayout:
            size_hint_y: None
            height: dp(60)
            padding: dp(10)
            spacing: dp(10)
            canvas.before:
                Color:
                    rgba: 0.2, 0.6, 1, 1
                Rectangle:
                    pos: self.pos
                    size: self.size
            
            Button:
                text: '←'
                size_hint_x: 0.15
                font_size: sp(24)
                on_release: root.go_back()
            
            Label:
                text: 'Mon Profil'
                font_size: sp(18)
                bold: True
                size_hint_x: 0.7
            
            Widget:
                size_hint_x: 0.15
        
        ScrollView:
            do_scroll_x: False
            
            BoxLayout:
                orientation: 'vertical'
                size_hint_y: None
                height: self.minimum_height
                padding: dp(20)
                spacing: dp(20)
                
                # Avatar et nom
                BoxLayout:
                    orientation: 'vertical'
                    size_hint_y: None
                    height: dp(180)
                    spacing: dp(10)
                    
                    AsyncImage:
                        source: root.avatar if root.avatar else 'assets/default_avatar.png'
                        size_hint: None, None
                        size: dp(120), dp(120)
                        pos_hint: {'center_x': 0.5}
                        allow_stretch: True
                    
                    Label:
                        text: root.username
                        font_size: sp(20)
                        bold: True
                        size_hint_y: None
                        height: dp(30)
                    
                    Label:
                        text: root.email
                        font_size: sp(14)
                        color: 0.6, 0.6, 0.6, 1
                        size_hint_y: None
                        height: dp(20)
                
                # Statistiques
                BoxLayout:
                    size_hint_y: None
                    height: dp(80)
                    spacing: dp(10)
                    
                    BoxLayout:
                        orientation: 'vertical'
                        
                        Label:
                            text: root.articles_count
                            font_size: sp(24)
                            bold: True
                        
                        Label:
                            text: 'Articles'
                            font_size: sp(12)
                            color: 0.6, 0.6, 0.6, 1
                    
                    BoxLayout:
                        orientation: 'vertical'
                        
                        Label:
                            text: root.followers_count
                            font_size: sp(24)
                            bold: True
                        
                        Label:
                            text: 'Abonnés'
                            font_size: sp(12)
                            color: 0.6, 0.6, 0.6, 1
                    
                    BoxLayout:
                        orientation: 'vertical'
                        
                        Label:
                            text: root.following_count
                            font_size: sp(24)
                            bold: True
                        
                        Label:
                            text: 'Abonnements'
                            font_size: sp(12)
                            color: 0.6, 0.6, 0.6, 1
                
                # Biographie
                BoxLayout:
                    orientation: 'vertical'
                    size_hint_y: None
                    height: dp(100)
                    spacing: dp(5)
                    
                    Label:
                        text: 'À propos'
                        font_size: sp(16)
                        bold: True
                        size_hint_y: None
                        height: dp(25)
                        halign: 'left'
                        text_size: self.size
                    
                    Label:
                        text: root.bio if root.bio else 'Aucune biographie'
                        font_size: sp(13)
                        color: 0.4, 0.4, 0.4, 1
                        size_hint_y: None
                        height: self.texture_size[1]
                        text_size: self.width, None
                        halign: 'left'
                        valign: 'top'
                
                # Bouton déconnexion
                Button:
                    text: 'Se déconnecter'
                    size_hint_y: None
                    height: dp(50)
                    background_color: 1, 0.3, 0.3, 1
                    on_release: root.logout()
''')


class ProfileScreen(Screen):
    """Écran de profil utilisateur"""
    
    username = StringProperty('Utilisateur')
    email = StringProperty('')
    avatar = StringProperty('')
    bio = StringProperty('')
    articles_count = StringProperty('0')
    followers_count = StringProperty('0')
    following_count = StringProperty('0')
    
    def on_enter(self):
        """Appelé quand l'écran devient actif"""
        self.load_profile()
    
    def load_profile(self):
        """Charger les informations du profil"""
        app = App.get_running_app()
        
        if app.current_user:
            user = app.current_user
            
            self.username = user.get('username', 'Utilisateur')
            self.email = user.get('email', '')
            self.avatar = user.get('avatar', '')
            self.bio = user.get('bio', '')
            
            profile = user.get('profile', {})
            self.articles_count = str(profile.get('articles_count', 0))
            self.followers_count = str(profile.get('followers_count', 0))
            self.following_count = str(profile.get('following_count', 0))
    
    def logout(self):
        """Déconnexion"""
        app = App.get_running_app()
        app.logout()
    
    def go_back(self):
        """Retour à l'écran précédent"""
        app = App.get_running_app()
        app.go_back()
