"""
Thème minimal et épuré
"""

class Theme:
    # Couleurs principales - Palette minimaliste
    PRIMARY = (0.2, 0.2, 0.2, 1)  # Gris foncé élégant
    PRIMARY_DARK = (0.1, 0.1, 0.1, 1)
    PRIMARY_LIGHT = (0.95, 0.95, 0.95, 1)
    
    ACCENT = (0.3, 0.6, 0.9, 1)  # Bleu doux pour les accents
    
    # Couleurs de fond - Beaucoup de blanc
    BACKGROUND = (0.98, 0.98, 0.98, 1)  # Blanc cassé
    SURFACE = (1, 1, 1, 1)  # Blanc pur
    CARD_BG = (1, 1, 1, 1)  # Blanc pur
    
    # Texte - Contraste doux
    TEXT_PRIMARY = (0.2, 0.2, 0.2, 1)  # Gris très foncé
    TEXT_SECONDARY = (0.6, 0.6, 0.6, 1)  # Gris moyen
    TEXT_LIGHT = (0.75, 0.75, 0.75, 1)  # Gris clair
    TEXT_ON_PRIMARY = (1, 1, 1, 1)  # Blanc
    
    # Bordures ultra fines
    BORDER = (0.92, 0.92, 0.92, 1)
    BORDER_LIGHT = (0.96, 0.96, 0.96, 1)
    
    # Ombres subtiles
    SHADOW_LIGHT = (0, 0, 0, 0.03)
    SHADOW = (0, 0, 0, 0.06)
    
    # States
    SUCCESS = (0.4, 0.7, 0.4, 1)  # Vert doux
    ERROR = (0.9, 0.3, 0.3, 1)  # Rouge doux
    
    # Dimensions - Beaucoup d'espace
    CARD_RADIUS = 16
    BUTTON_RADIUS = 12
    SPACING = 24  # Espacement généreux
    PADDING = 32  # Beaucoup de padding
    MARGIN = 20
