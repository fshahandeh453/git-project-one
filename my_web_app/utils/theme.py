import flet as ft

class FashionTheme:
    """تم مخصوص فروشگاه لباس زنانه"""
    
    # رنگ‌های اصلی
    PRIMARY_COLOR = ft.colors.PINK_400
    PRIMARY_LIGHT = ft.colors.PINK_200
    PRIMARY_DARK = ft.colors.PINK_700
    
    SECONDARY_COLOR = ft.colors.PURPLE_300
    ACCENT_COLOR = ft.colors.DEEP_ORANGE_300
    
    # رنگ‌های تخصصی
    DRESSES_COLOR = ft.colors.PINK_400
    TOPS_COLOR = ft.colors.PURPLE_300
    PANTS_COLOR = ft.colors.BLUE_400
    SKIRTS_COLOR = ft.colors.PURPLE_400
    OUTERWEAR_COLOR = ft.colors.BROWN_400
    ACCESSORIES_COLOR = ft.colors.ORANGE_400
    LINGERIE_COLOR = ft.colors.PINK_200
    
    SUCCESS_COLOR = ft.colors.GREEN_400
    WARNING_COLOR = ft.colors.ORANGE_400
    ERROR_COLOR = ft.colors.RED_400
    
    # رنگ‌های متن
    TEXT_PRIMARY = ft.colors.GREY_800
    TEXT_SECONDARY = ft.colors.GREY_600
    TEXT_LIGHT = ft.colors.GREY_400
    
    # رنگ‌های پس‌زمینه
    BACKGROUND_COLOR = ft.colors.PINK_50
    SURFACE_COLOR = ft.colors.WHITE
    CARD_SHADOW = ft.colors.PINK_100
    
    @staticmethod
    def get_theme() -> ft.Theme:
        return ft.Theme(
            color_scheme_seed=FashionTheme.PRIMARY_COLOR,
            visual_density=ft.ThemeVisualDensity.STANDARD,
        )
    
    @staticmethod
    def get_category_color(category_slug: str) -> str:
        color_map = {
            'dresses': FashionTheme.DRESSES_COLOR,
            'tops-blouses': FashionTheme.TOPS_COLOR,
            'pants-jeans': FashionTheme.PANTS_COLOR,
            'skirts': FashionTheme.SKIRTS_COLOR,
            'outerwear': FashionTheme.OUTERWEAR_COLOR,
            'accessories': FashionTheme.ACCESSORIES_COLOR,
            'lingerie': FashionTheme.LINGERIE_COLOR,
        }
        return color_map.get(category_slug, FashionTheme.PRIMARY_COLOR)
    
    @staticmethod
    def gradient_colors(category_color: str) -> list:
        gradients = {
            ft.colors.PINK_400: [ft.colors.PINK_300, ft.colors.PINK_500],
            ft.colors.PURPLE_300: [ft.colors.PURPLE_200, ft.colors.PURPLE_400],
            ft.colors.BLUE_400: [ft.colors.BLUE_300, ft.colors.BLUE_500],
            ft.colors.BROWN_400: [ft.colors.BROWN_300, ft.colors.BROWN_500],
            ft.colors.ORANGE_400: [ft.colors.ORANGE_300, ft.colors.ORANGE_500],
        }
        return gradients.get(category_color, [ft.colors.PINK_300, ft.colors.PINK_500])
