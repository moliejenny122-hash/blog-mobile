"""
Écran des paramètres de l'application
Emplacement: kivy_blog_app/screens/settings_screen.py
"""

from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.switch import Switch
from kivy.app import App
from kivy.properties import BooleanProperty, StringProperty
from kivy.lang import Builder

Builder.load_string('''
<SettingItem>:
    orientation: 'horizontal'
    size_hint_y: None
    height: dp(50)
    padding: dp(10)
    spacing: dp(10)
    
    Label:
        text: root.label_text
        font_size: sp(14)
        color: 0.2, 0.2, 0.2, 1
        halign: 'left'
        text_size: self.size
        size_hint_x: 0.7
    
    Switch:
        id: switch_widget
        active: root.is_active
        size_hint_x: 0.3
        on_active: root.on_switch_change(self.active)

<SettingsScreen>:
    name: 'settings'
    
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
                text: 'Paramètres'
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
                padding: dp(10)
                spacing: dp(5)
                
                # Section Notifications
                Label:
                    text: 'Notifications'
                    font_size: sp(16)
                    bold: True
                    size_hint_y: None
                    height: dp(40)
                    halign: 'left'
                    text_size: self.size
                    padding: [dp(10), 0]
                
                SettingItem:
                    id: notif_enabled
                    label_text: 'Activer les notifications'
                    is_active: root.notifications_enabled
                    on_value_changed: root.on_notifications_changed(args[1])
                
                SettingItem:
                    id: notif_articles
                    label_text: 'Nouveaux articles'
                    is_active: root.notify_articles
                    on_value_changed: root.on_notify_articles_changed(args[1])
                
                SettingItem:
                    id: notif_comments
                    label_text: 'Nouveaux commentaires'
                    is_active: root.notify_comments
                    on_value_changed: root.on_notify_comments_changed(args[1])
                
                Widget:
                    size_hint_y: None
                    height: dp(20)
                
                # Section Mode hors-ligne
                Label:
                    text: 'Mode hors-ligne'
                    font_size: sp(16)
                    bold: True
                    size_hint_y: None
                    height: dp(40)
                    halign: 'left'
                    text_size: self.size
                    padding: [dp(10), 0]
                
                SettingItem:
                    id: auto_sync
                    label_text: 'Synchronisation automatique'
                    is_active: root.auto_sync
                    on_value_changed: root.on_auto_sync_changed(args[1])
                
                BoxLayout:
                    orientation: 'horizontal'
                    size_hint_y: None
                    height: dp(50)
                    padding: dp(10)
                    spacing: dp(10)
                    
                    Label:
                        text: f'Stockage utilisé: {root.storage_size}'
                        font_size: sp(14)
                        color: 0.5, 0.5, 0.5, 1
                        halign: 'left'
                        text_size: self.size
                        size_hint_x: 0.7
                    
                    Button:
                        text: 'Vider'
                        size_hint_x: 0.3
                        on_release: root.clear_offline_data()
                
                Widget:
                    size_hint_y: None
                    height: dp(20)
                
                # Section Serveur
                Label:
                    text: 'Serveur'
                    font_size: sp(16)
                    bold: True
                    size_hint_y: None
                    height: dp(40)
                    halign: 'left'
                    text_size: self.size
                    padding: [dp(10), 0]
                
                BoxLayout:
                    orientation: 'vertical'
                    size_hint_y: None
                    height: dp(100)
                    padding: dp(10)
                    spacing: dp(5)
                    
                    Label:
                        text: 'URL du serveur'
                        font_size: sp(13)
                        size_hint_y: None
                        height: dp(25)
                        halign: 'left'
                        text_size: self.size
                    
                    TextInput:
                        id: server_url_input
                        text: root.server_url
                        multiline: False
                        size_hint_y: None
                        height: dp(40)
                    
                    Button:
                        text: 'Sauvegarder'
                        size_hint_y: None
                        height: dp(35)
                        on_release: root.save_server_url()
                
                Widget:
                    size_hint_y: None
                    height: dp(20)
                
                # Section À propos
                Label:
                    text: 'À propos'
                    font_size: sp(16)
                    bold: True
                    size_hint_y: None
                    height: dp(40)
                    halign: 'left'
                    text_size: self.size
                    padding: [dp(10), 0]
                
                Label:
                    text: 'Blog Mobile v1.0.0'
                    font_size: sp(13)
                    color: 0.5, 0.5, 0.5, 1
                    size_hint_y: None
                    height: dp(30)
                    halign: 'center'
                
                Label:
                    text: 'Développé avec Kivy'
                    font_size: sp(12)
                    color: 0.6, 0.6, 0.6, 1
                    size_hint_y: None
                    height: dp(25)
                    halign: 'center'
                
                Widget:
                    size_hint_y: None
                    height: dp(30)
''')


class SettingItem(BoxLayout):
    """Widget pour un paramètre avec switch"""
    
    label_text = StringProperty('')
    is_active = BooleanProperty(False)
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.register_event_type('on_value_changed')
    
    def on_switch_change(self, value):
        """Appelé quand le switch change"""
        self.is_active = value
        self.dispatch('on_value_changed', value)
    
    def on_value_changed(self, *args):
        """Event handler"""
        pass


class SettingsScreen(Screen):
    """Écran des paramètres"""
    
    notifications_enabled = BooleanProperty(True)
    notify_articles = BooleanProperty(True)
    notify_comments = BooleanProperty(True)
    auto_sync = BooleanProperty(False)
    storage_size = StringProperty('0 Ko')
    server_url = StringProperty('http://127.0.0.1:8000')
    
    def on_enter(self):
        """Appelé quand l'écran devient actif"""
        self.load_settings()
    
    def load_settings(self):
        """Charger les paramètres sauvegardés"""
        app = App.get_running_app()
        
        self.notifications_enabled = app.storage_service.get_setting('notifications_enabled', True)
        self.notify_articles = app.storage_service.get_setting('notify_articles', True)
        self.notify_comments = app.storage_service.get_setting('notify_comments', True)
        self.auto_sync = app.storage_service.get_setting('auto_sync', False)
        self.server_url = app.storage_service.get_setting('base_url', 'http://127.0.0.1:8000')
        
        # Calculer la taille du stockage
        self.storage_size = app.storage_service.format_storage_size()
    
    def on_notifications_changed(self, value):
        """Callback pour le changement des notifications"""
        self.notifications_enabled = value
        app = App.get_running_app()
        app.storage_service.save_setting('notifications_enabled', value)
    
    def on_notify_articles_changed(self, value):
        """Callback pour les notifications d'articles"""
        self.notify_articles = value
        app = App.get_running_app()
        app.storage_service.save_setting('notify_articles', value)
    
    def on_notify_comments_changed(self, value):
        """Callback pour les notifications de commentaires"""
        self.notify_comments = value
        app = App.get_running_app()
        app.storage_service.save_setting('notify_comments', value)
    
    def on_auto_sync_changed(self, value):
        """Callback pour la synchronisation automatique"""
        self.auto_sync = value
        app = App.get_running_app()
        app.storage_service.save_setting('auto_sync', value)
    
    def save_server_url(self):
        """Sauvegarder l'URL du serveur"""
        new_url = self.ids.server_url_input.text.strip()
        
        if not new_url:
            return
        
        app = App.get_running_app()
        app.storage_service.save_setting('base_url', new_url)
        app.api_service.base_url = new_url.rstrip('/')
        
        app.notification_service.notify_success("URL du serveur mise à jour")
    
    def clear_offline_data(self):
        """Vider les données hors-ligne"""
        app = App.get_running_app()
        
        if app.storage_service.clear_offline_data():
            self.storage_size = '0 Ko'
            app.notification_service.notify_success("Données hors-ligne supprimées")
        else:
            app.notification_service.notify_error("Erreur lors de la suppression")
    
    def go_back(self):
        """Retour à l'écran précédent"""
        app = App.get_running_app()
        app.go_back()
