"""
Application Mobile Kivy pour Blog Django
Fichier principal de l'application
Emplacement: kivy_blog_app/main.py
"""

from kivy.app import App
from kivy.uix.screenmanager import ScreenManager, Screen, SlideTransition
from kivy.core.window import Window
from kivy.clock import Clock
from kivy.logger import Logger
import json
import os

from screens.login_screen import LoginScreen
from screens.home_screen import HomeScreen
from screens.article_detail_screen import ArticleDetailScreen
from screens.profile_screen import ProfileScreen

from services.api_service import APIService
from services.storage_service import StorageService
from services.notification_service import NotificationService

Window.softinput_mode = "below_target"
Window.keyboard_anim_args = {'d': 0.2, 't': 'in_out_expo'}


class BlogApp(App):
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.api_service = None
        self.storage_service = None
        self.notification_service = None
        self.current_user = None
        self.auth_token = None
        
    def build(self):
        self.title = "Mon Blog"
        self.initialize_services()
        self.screen_manager = ScreenManager(transition=SlideTransition())
        self.screen_manager.add_widget(LoginScreen(name='login'))
        self.screen_manager.add_widget(HomeScreen(name='home'))
        self.screen_manager.add_widget(ArticleDetailScreen(name='article_detail'))
        self.screen_manager.add_widget(ProfileScreen(name='profile'))
        Clock.schedule_once(self.check_login_status, 0.5)
        return self.screen_manager
    
    def initialize_services(self):
        self.storage_service = StorageService()
        base_url = self.storage_service.get_setting('base_url', 'http://127.0.0.1:8000')
        self.api_service = APIService(base_url)
        self.notification_service = NotificationService()
        
    def check_login_status(self, dt):
        self.screen_manager.current = 'login'
        Logger.info("App: Affichage écran login")
    
    def login(self, username, password, callback=None):
        def on_success(response):
            self.auth_token = response.get('access')
            self.current_user = response.get('user')
            self.storage_service.save_auth_data({
                'token': self.auth_token,
                'refresh': response.get('refresh'),
                'user': self.current_user
            })
            self.api_service.set_auth_token(self.auth_token)
            self.screen_manager.current = 'home'
            if callback:
                callback(True, "Connexion réussie")
        
        def on_error(error):
            Logger.error(f"App: Erreur de connexion - {error}")
            if callback:
                callback(False, str(error))
        
        self.api_service.login(username, password, on_success, on_error)
    
    def logout(self):
        self.storage_service.clear_auth_data()
        self.auth_token = None
        self.current_user = None
        self.api_service.set_auth_token(None)
        self.screen_manager.current = 'login'
        self.notification_service.show_notification("Déconnexion", "Vous avez été déconnecté avec succès")
    
    def go_to_article(self, article_slug):
        article_screen = self.screen_manager.get_screen('article_detail')
        article_screen.load_article(article_slug)
        self.screen_manager.current = 'article_detail'
    
    def go_back(self):
        if self.screen_manager.current != 'home':
            self.screen_manager.transition.direction = 'right'
            self.screen_manager.current = 'home'
            self.screen_manager.transition.direction = 'left'
    
    def on_pause(self):
        return True
    
    def on_resume(self):
        pass


if __name__ == '__main__':
    BlogApp().run()
