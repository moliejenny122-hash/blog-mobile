from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.scrollview import ScrollView
from kivy.uix.gridlayout import GridLayout
from kivy.app import App
from kivy.properties import ListProperty, BooleanProperty, StringProperty
from kivy.graphics import Color, Rectangle

class HomeScreen(Screen):
    articles = ListProperty([])
    is_loading = BooleanProperty(False)
    status_message = StringProperty('')
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        
        main_layout = BoxLayout(orientation='vertical')
        
        # Barre de navigation
        nav_bar = BoxLayout(size_hint_y=None, height=60, spacing=10, padding=10)
        with nav_bar.canvas.before:
            Color(0.2, 0.6, 1, 1)
            self.nav_rect = Rectangle(pos=nav_bar.pos, size=nav_bar.size)
        nav_bar.bind(pos=self._update_nav_rect, size=self._update_nav_rect)
        
        nav_bar.add_widget(Label(text='Mon Blog', font_size='20sp', bold=True))
        
        btn_profile = Button(text='Profil', size_hint_x=0.2)
        btn_profile.bind(on_press=lambda x: self.go_to_profile())
        nav_bar.add_widget(btn_profile)
        
        main_layout.add_widget(nav_bar)
        
        # Message de statut
        self.status_label = Label(text='', size_hint_y=None, height=40)
        main_layout.add_widget(self.status_label)
        
        # Zone de contenu scrollable
        scroll = ScrollView()
        self.articles_container = GridLayout(cols=1, spacing=10, padding=10, size_hint_y=None)
        self.articles_container.bind(minimum_height=self.articles_container.setter('height'))
        scroll.add_widget(self.articles_container)
        main_layout.add_widget(scroll)
        
        self.add_widget(main_layout)
    
    def _update_nav_rect(self, instance, value):
        self.nav_rect.pos = instance.pos
        self.nav_rect.size = instance.size
    
    def on_enter(self):
        self.load_articles()
    
    def load_articles(self):
        app = App.get_running_app()
        if app.auth_token:
            self.is_loading = True
            self.status_label.text = 'Chargement des articles...'
            app.api_service.get_articles(
                page=1,
                success_callback=self.on_articles_loaded,
                error_callback=self.on_articles_error
            )
        else:
            self.status_label.text = 'Non connecte - Mode hors ligne'
    
    def on_articles_loaded(self, response):
        self.is_loading = False
        self.status_label.text = ''
        articles = response.get('results', [])
        self.articles = articles
        self.display_articles()
    
    def on_articles_error(self, error):
        self.is_loading = False
        self.status_label.text = 'Erreur: {}'.format(str(error))
    
    def display_articles(self):
        self.articles_container.clear_widgets()
        for article in self.articles:
            article_widget = BoxLayout(orientation='vertical', size_hint_y=None, height=100, padding=5)
            article_widget.add_widget(Label(text=article.get('title', 'Sans titre'), font_size='16sp', bold=True))
            article_widget.add_widget(Label(text='Par {}'.format(article.get('author', {}).get('username', 'Anonyme')), font_size='12sp'))
            self.articles_container.add_widget(article_widget)
    
    def go_to_profile(self):
        app = App.get_running_app()
        app.screen_manager.current = 'profile'
