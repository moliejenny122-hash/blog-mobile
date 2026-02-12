"""
Écran de connexion
Emplacement: kivy_blog_app/screens/login_screen.py
"""

from kivy.uix.screenmanager import Screen
from kivy.app import App
from kivy.properties import BooleanProperty, StringProperty
from kivy.lang import Builder

# Chargement du design KV
Builder.load_string('''
<LoginScreen>:
    name: 'login'
    
    BoxLayout:
        orientation: 'vertical'
        padding: dp(20)
        spacing: dp(15)
        
        # Logo et titre
        BoxLayout:
            size_hint_y: 0.3
            orientation: 'vertical'
            
            Widget:
                size_hint_y: 0.3
            
            Label:
                text: 'Mon Blog'
                font_size: sp(32)
                bold: True
                size_hint_y: None
                height: dp(50)
            
            Label:
                text: 'Connexion à votre compte'
                font_size: sp(16)
                color: 0.7, 0.7, 0.7, 1
                size_hint_y: None
                height: dp(30)
        
        # Formulaire de connexion
        BoxLayout:
            orientation: 'vertical'
            size_hint_y: 0.5
            spacing: dp(10)
            
            # Champ username
            BoxLayout:
                orientation: 'vertical'
                size_hint_y: None
                height: dp(80)
                spacing: dp(5)
                
                Label:
                    text: 'Nom d\\'utilisateur'
                    size_hint_y: None
                    height: dp(25)
                    halign: 'left'
                    text_size: self.size
                
                TextInput:
                    id: username_input
                    multiline: False
                    hint_text: 'Entrez votre nom d\\'utilisateur'
                    size_hint_y: None
                    height: dp(50)
                    padding: [dp(10), dp(15)]
                    on_text_validate: password_input.focus = True
            
            # Champ password
            BoxLayout:
                orientation: 'vertical'
                size_hint_y: None
                height: dp(80)
                spacing: dp(5)
                
                Label:
                    text: 'Mot de passe'
                    size_hint_y: None
                    height: dp(25)
                    halign: 'left'
                    text_size: self.size
                
                TextInput:
                    id: password_input
                    multiline: False
                    password: True
                    hint_text: 'Entrez votre mot de passe'
                    size_hint_y: None
                    height: dp(50)
                    padding: [dp(10), dp(15)]
                    on_text_validate: root.do_login()
            
            # Message d'erreur
            Label:
                id: error_label
                text: root.error_message
                color: 1, 0, 0, 1
                size_hint_y: None
                height: dp(30)
                opacity: 1 if root.error_message else 0
            
            # Bouton de connexion
            Button:
                text: 'Se connecter'
                size_hint_y: None
                height: dp(50)
                disabled: root.is_loading
                background_color: 0.2, 0.6, 1, 1
                on_release: root.do_login()
            
            # Indicateur de chargement
            BoxLayout:
                size_hint_y: None
                height: dp(40)
                
                Label:
                    text: 'Connexion en cours...'
                    opacity: 1 if root.is_loading else 0
        
        # Bouton mode démo/hors-ligne
        BoxLayout:
            size_hint_y: 0.2
            orientation: 'vertical'
            spacing: dp(10)
            
            Widget:
            
            Button:
                text: 'Mode lecture hors-ligne'
                size_hint_y: None
                height: dp(45)
                background_color: 0.5, 0.5, 0.5, 1
                on_release: root.go_offline_mode()
            
            Widget:
''')


class LoginScreen(Screen):
    """Écran de connexion"""
    
    is_loading = BooleanProperty(False)
    error_message = StringProperty('')
    
    def do_login(self):
        """Effectuer la connexion"""
        username = self.ids.username_input.text.strip()
        password = self.ids.password_input.text.strip()
        
        # Validation
        if not username or not password:
            self.error_message = 'Veuillez remplir tous les champs'
            return
        
        # Réinitialiser le message d'erreur
        self.error_message = ''
        self.is_loading = True
        
        # Appeler le service de connexion
        app = App.get_running_app()
        app.login(username, password, self.on_login_result)
    
    def on_login_result(self, success, message):
        """Callback après tentative de connexion"""
        self.is_loading = False
        
        if not success:
            self.error_message = message
        else:
            # Réinitialiser le formulaire
            self.ids.username_input.text = ''
            self.ids.password_input.text = ''
            self.error_message = ''
    
    def go_offline_mode(self):
        """Passer en mode lecture hors-ligne"""
        app = App.get_running_app()
        
        # Vérifier s'il y a des articles sauvegardés
        saved_articles = app.storage_service.get_saved_articles()
        
        if saved_articles:
            # Aller directement à l'écran d'accueil en mode hors-ligne
            app.screen_manager.current = 'home'
            app.notification_service.show_notification(
                "Mode hors-ligne",
                f"{len(saved_articles)} articles disponibles"
            )
        else:
            self.error_message = 'Aucun article hors-ligne disponible'
