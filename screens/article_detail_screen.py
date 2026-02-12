"""
Écran de détail d'un article avec commentaires
Emplacement: kivy_blog_app/screens/article_detail_screen.py
"""

from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.app import App
from kivy.properties import StringProperty, ListProperty, BooleanProperty
from kivy.lang import Builder
from kivy.metrics import dp

Builder.load_string('''
<CommentWidget>:
    orientation: 'vertical'
    size_hint_y: None
    height: self.minimum_height
    padding: [dp(10), dp(5)]
    spacing: dp(5)
    canvas.before:
        Color:
            rgba: 0.98, 0.98, 0.98, 1
        RoundedRectangle:
            pos: self.pos
            size: self.size
            radius: [dp(5)]
    
    BoxLayout:
        size_hint_y: None
        height: dp(25)
        spacing: dp(5)
        
        Label:
            text: root.author_name
            font_size: sp(13)
            bold: True
            color: 0.2, 0.2, 0.2, 1
            size_hint_x: 0.7
            halign: 'left'
            text_size: self.size
        
        Label:
            text: root.created_at
            font_size: sp(11)
            color: 0.6, 0.6, 0.6, 1
            size_hint_x: 0.3
            halign: 'right'
            text_size: self.size
    
    Label:
        text: root.content
        font_size: sp(13)
        color: 0.3, 0.3, 0.3, 1
        size_hint_y: None
        height: self.texture_size[1] + dp(10)
        text_size: self.width, None
        halign: 'left'
        valign: 'top'
    
    BoxLayout:
        size_hint_y: None
        height: dp(30) if root.has_replies else 0
        opacity: 1 if root.has_replies else 0
        
        Button:
            text: f'Voir {root.replies_count} réponse(s)'
            size_hint_x: 0.5
            font_size: sp(11)
            on_release: root.toggle_replies()

<ArticleDetailScreen>:
    name: 'article_detail'
    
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
                text: 'Article'
                font_size: sp(18)
                bold: True
                size_hint_x: 0.7
            
            Button:
                text: '💾'
                size_hint_x: 0.15
                on_release: root.save_article_offline()
        
        ScrollView:
            do_scroll_x: False
            
            BoxLayout:
                orientation: 'vertical'
                size_hint_y: None
                height: self.minimum_height
                padding: dp(15)
                spacing: dp(15)
                
                # Image vedette
                AsyncImage:
                    source: root.featured_image if root.featured_image else 'assets/placeholder.png'
                    size_hint_y: None
                    height: dp(200)
                    allow_stretch: True
                    keep_ratio: True
                
                # Titre
                Label:
                    text: root.title
                    font_size: sp(22)
                    bold: True
                    color: 0, 0, 0, 1
                    size_hint_y: None
                    height: self.texture_size[1] + dp(10)
                    text_size: self.width, None
                    halign: 'left'
                    valign: 'top'
                
                # Métadonnées
                BoxLayout:
                    size_hint_y: None
                    height: dp(30)
                    spacing: dp(10)
                    
                    Label:
                        text: f'Par {root.author_name}'
                        font_size: sp(13)
                        color: 0.5, 0.5, 0.5, 1
                        size_hint_x: 0.5
                        halign: 'left'
                        text_size: self.size
                    
                    Label:
                        text: root.published_date
                        font_size: sp(12)
                        color: 0.6, 0.6, 0.6, 1
                        size_hint_x: 0.5
                        halign: 'right'
                        text_size: self.size
                
                # Statistiques
                BoxLayout:
                    size_hint_y: None
                    height: dp(30)
                    spacing: dp(20)
                    
                    Button:
                        text: f'❤ {root.likes_count}'
                        size_hint_x: 0.33
                        on_release: root.toggle_like()
                        background_color: (1, 0.3, 0.3, 1) if root.is_liked else (0.9, 0.9, 0.9, 1)
                    
                    Label:
                        text: f'💬 {root.comments_count}'
                        size_hint_x: 0.33
                        halign: 'center'
                        color: 0.5, 0.5, 0.5, 1
                    
                    Label:
                        text: f'👁 {root.views_count}'
                        size_hint_x: 0.33
                        halign: 'right'
                        color: 0.5, 0.5, 0.5, 1
                
                # Contenu (HTML converti)
                Label:
                    text: root.content
                    font_size: sp(14)
                    color: 0.2, 0.2, 0.2, 1
                    size_hint_y: None
                    height: self.texture_size[1] + dp(20)
                    text_size: self.width, None
                    halign: 'left'
                    valign: 'top'
                    markup: True
                
                # Section commentaires
                BoxLayout:
                    orientation: 'vertical'
                    size_hint_y: None
                    height: self.minimum_height
                    spacing: dp(10)
                    
                    Label:
                        text: f'Commentaires ({root.comments_count})'
                        font_size: sp(18)
                        bold: True
                        color: 0, 0, 0, 1
                        size_hint_y: None
                        height: dp(30)
                        halign: 'left'
                        text_size: self.size
                    
                    # Formulaire de commentaire
                    BoxLayout:
                        orientation: 'vertical'
                        size_hint_y: None
                        height: dp(120)
                        spacing: dp(5)
                        
                        TextInput:
                            id: comment_input
                            hint_text: 'Écrire un commentaire...'
                            multiline: True
                            size_hint_y: None
                            height: dp(80)
                        
                        Button:
                            text: 'Publier le commentaire'
                            size_hint_y: None
                            height: dp(35)
                            background_color: 0.2, 0.6, 1, 1
                            on_release: root.post_comment()
                    
                    # Liste des commentaires
                    BoxLayout:
                        id: comments_container
                        orientation: 'vertical'
                        size_hint_y: None
                        height: self.minimum_height
                        spacing: dp(8)
''')


class CommentWidget(BoxLayout):
    """Widget pour afficher un commentaire"""
    
    author_name = StringProperty('')
    content = StringProperty('')
    created_at = StringProperty('')
    has_replies = BooleanProperty(False)
    replies_count = StringProperty('0')
    
    def __init__(self, comment_data, **kwargs):
        super().__init__(**kwargs)
        
        author = comment_data.get('author', {})
        self.author_name = author.get('username', 'Anonyme')
        self.content = comment_data.get('content', '')
        self.created_at = self._format_date(comment_data.get('created_at', ''))
        
        replies = comment_data.get('replies', [])
        self.has_replies = len(replies) > 0
        self.replies_count = str(len(replies))
        self.replies_data = replies
    
    def _format_date(self, date_string):
        """Formater la date"""
        if not date_string:
            return ''
        
        try:
            from datetime import datetime
            date_obj = datetime.fromisoformat(date_string.replace('Z', '+00:00'))
            return date_obj.strftime('%d/%m/%Y %H:%M')
        except:
            return date_string[:16] if len(date_string) >= 16 else ''
    
    def toggle_replies(self):
        """Afficher/masquer les réponses"""
        # TODO: Implémenter l'affichage des réponses imbriquées
        pass


class ArticleDetailScreen(Screen):
    """Écran de détail d'un article"""
    
    article_slug = StringProperty('')
    title = StringProperty('Chargement...')
    content = StringProperty('')
    author_name = StringProperty('')
    featured_image = StringProperty('')
    published_date = StringProperty('')
    likes_count = StringProperty('0')
    comments_count = StringProperty('0')
    views_count = StringProperty('0')
    is_liked = BooleanProperty(False)
    comments = ListProperty([])
    
    def load_article(self, slug):
        """Charger un article"""
        self.article_slug = slug
        app = App.get_running_app()
        
        # Essayer de charger depuis le cache d'abord
        cached_article = app.storage_service.get_article_detail(slug)
        
        if cached_article:
            self.display_article(cached_article)
        
        # Charger depuis l'API si connecté
        if app.auth_token:
            app.api_service.get_article_detail(
                slug,
                success_callback=self.on_article_loaded,
                error_callback=self.on_article_error
            )
    
    def on_article_loaded(self, article_data):
        """Callback quand l'article est chargé"""
        app = App.get_running_app()
        
        # Sauvegarder dans le cache
        app.storage_service.save_article_detail(self.article_slug, article_data)
        
        # Afficher l'article
        self.display_article(article_data)
    
    def on_article_error(self, error):
        """Callback en cas d'erreur"""
        app = App.get_running_app()
        app.notification_service.notify_error(f"Erreur de chargement: {error}")
    
    def display_article(self, article_data):
        """Afficher les données de l'article"""
        self.title = article_data.get('title', 'Sans titre')
        
        # Convertir le HTML en texte simple (simplification)
        content_html = article_data.get('content_html', '')
        self.content = self._html_to_text(content_html)
        
        author = article_data.get('author', {})
        self.author_name = author.get('username', 'Anonyme')
        
        self.featured_image = article_data.get('featured_image', '')
        self.published_date = self._format_date(article_data.get('published_at', ''))
        
        self.likes_count = str(article_data.get('likes_count', 0))
        self.comments_count = str(article_data.get('comments_count', 0))
        self.views_count = str(article_data.get('views_count', 0))
        self.is_liked = article_data.get('is_liked', False)
        
        # Afficher les commentaires
        comments = article_data.get('comments', [])
        self.display_comments(comments)
    
    def _html_to_text(self, html):
        """Convertir HTML en texte simple (basique)"""
        # Simplification : retirer les balises HTML
        import re
        text = re.sub('<[^<]+?>', '', html)
        return text
    
    def _format_date(self, date_string):
        """Formater la date"""
        if not date_string:
            return ''
        
        try:
            from datetime import datetime
            date_obj = datetime.fromisoformat(date_string.replace('Z', '+00:00'))
            return date_obj.strftime('%d/%m/%Y')
        except:
            return date_string[:10] if len(date_string) >= 10 else ''
    
    def display_comments(self, comments):
        """Afficher les commentaires"""
        container = self.ids.comments_container
        container.clear_widgets()
        
        for comment in comments:
            widget = CommentWidget(comment)
            container.add_widget(widget)
    
    def post_comment(self):
        """Publier un commentaire"""
        comment_text = self.ids.comment_input.text.strip()
        
        if not comment_text:
            return
        
        app = App.get_running_app()
        
        if not app.auth_token:
            app.notification_service.notify_error("Vous devez être connecté pour commenter")
            return
        
        def on_success(response):
            app.notification_service.notify_success("Commentaire publié")
            self.ids.comment_input.text = ''
            # Recharger l'article pour voir le nouveau commentaire
            self.load_article(self.article_slug)
        
        def on_error(error):
            app.notification_service.notify_error(f"Erreur: {error}")
        
        app.api_service.create_comment(
            self.article_slug,
            comment_text,
            success_callback=on_success,
            error_callback=on_error
        )
    
    def toggle_like(self):
        """Liker/unliker l'article"""
        app = App.get_running_app()
        
        if not app.auth_token:
            app.notification_service.notify_error("Vous devez être connecté")
            return
        
        # TODO: Implémenter le like/unlike
        # Note: Nécessite l'article_id qui n'est pas dans le slug
        pass
    
    def save_article_offline(self):
        """Sauvegarder l'article pour une lecture hors-ligne"""
        app = App.get_running_app()
        app.notification_service.notify_success("Article sauvegardé hors-ligne")
    
    def go_back(self):
        """Retour à l'écran précédent"""
        app = App.get_running_app()
        app.go_back()
