"""
Service de notifications avec plyer
Emplacement: kivy_blog_app/services/notification_service.py
"""

from kivy.logger import Logger

try:
    from plyer import notification
    PLYER_AVAILABLE = True
except ImportError:
    PLYER_AVAILABLE = False
    Logger.warning("Notification: plyer n'est pas installé, notifications désactivées")


class NotificationService:
    """Service pour gérer les notifications push"""
    
    def __init__(self):
        self.enabled = PLYER_AVAILABLE
    
    def show_notification(self, title, message, timeout=10, app_icon=None):
        """
        Afficher une notification
        
        Args:
            title: Titre de la notification
            message: Message de la notification
            timeout: Durée d'affichage en secondes
            app_icon: Chemin vers l'icône de l'app (optionnel)
        """
        if not self.enabled:
            Logger.info(f"Notification: {title} - {message}")
            return
        
        try:
            notification.notify(
                title=title,
                message=message,
                app_name='Blog Mobile',
                app_icon=app_icon or '',
                timeout=timeout
            )
            Logger.info(f"Notification envoyée: {title}")
        except Exception as e:
            Logger.error(f"Notification: Erreur - {e}")
    
    def notify_new_article(self, article_title, author_name):
        """Notification pour un nouvel article"""
        self.show_notification(
            title="Nouvel article",
            message=f"{author_name} a publié '{article_title}'"
        )
    
    def notify_new_comment(self, article_title, commenter_name):
        """Notification pour un nouveau commentaire"""
        self.show_notification(
            title="Nouveau commentaire",
            message=f"{commenter_name} a commenté '{article_title}'"
        )
    
    def notify_comment_reply(self, article_title, replier_name):
        """Notification pour une réponse à un commentaire"""
        self.show_notification(
            title="Réponse à votre commentaire",
            message=f"{replier_name} a répondu sur '{article_title}'"
        )
    
    def notify_like(self, article_title, liker_name):
        """Notification pour un like"""
        self.show_notification(
            title="Nouveau like",
            message=f"{liker_name} a aimé '{article_title}'"
        )
    
    def notify_follow(self, follower_name):
        """Notification pour un nouvel abonné"""
        self.show_notification(
            title="Nouvel abonné",
            message=f"{follower_name} vous suit maintenant"
        )
    
    def notify_offline_sync(self, articles_count):
        """Notification de synchronisation hors-ligne"""
        self.show_notification(
            title="Synchronisation terminée",
            message=f"{articles_count} articles disponibles hors-ligne"
        )
    
    def notify_error(self, error_message):
        """Notification d'erreur"""
        self.show_notification(
            title="Erreur",
            message=error_message,
            timeout=5
        )
    
    def notify_success(self, success_message):
        """Notification de succès"""
        self.show_notification(
            title="Succès",
            message=success_message,
            timeout=5
        )
