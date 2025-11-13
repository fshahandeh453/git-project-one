import flet as ft
from models.category import Category
from utils.theme import FashionTheme
from typing import Callable, Optional

class CategoryCard(ft.UserControl):
    """کارت نمایش دسته‌بندی لباس زنانه"""
    
    def __init__(self, 
                 category: Category,
                 on_click: Optional[Callable] = None,
                 is_horizontal: bool = False,
                 width: Optional[float] = None,
                 height: Optional[float] = None,
                 show_trending: bool = True):
        super().__init__()
        self.category = category
        self.on_click = on_click
        self.is_horizontal = is_horizontal
        self.show_trending = show_trending
        self.card_width = width or (320 if is_horizontal else 200)
        self.card_height = height or (140 if is_horizontal else 220)
        self.is_hovered = False
    
    def build(self):
        gradient_colors = FashionTheme.gradient_colors(self.category.color)
        
        card_content = ft.Container(
            content=self._build_content(),
            width=self.card_width,
            height=self.card_height,
            padding=ft.padding.all(20),
            margin=ft.margin.all(8),
            border_radius=ft.border_radius.all(16),
            gradient=ft.LinearGradient(
                begin=ft.alignment.top_left,
                end=ft.alignment.bottom_right,
                colors=gradient_colors,
            ),
            shadow=ft.BoxShadow(
                spread_radius=2,
                blur_radius=12,
                color=ft.colors.with_opacity(0.25, self.category.color),
                offset=ft.Offset(0, 6),
            ),
            animate=ft.animation.Animation(400, ft.AnimationCurve.EASE_IN_OUT),
            animate_scale=ft.animation.Animation(200, ft.AnimationCurve.EASE_OUT),
        )
        
        if self.on_click:
            return ft.GestureDetector(
                content=card_content,
                on_tap=lambda _: self.on_click(self.category),
                on_enter=self._on_hover_enter,
                on_exit=self._on_hover_exit,
                mouse_cursor=ft.MouseCursor.CLICK,
            )
        
        return card_content
    
    def _on_hover_enter(self, e):
        self.is_hovered = True
        e.control.content.scale = 1.05
        e.control.content.shadow.blur_radius = 20
        e.control.update()
    
    def _on_hover_exit(self, e):
        self.is_hovered = False
        e.control.content.scale = 1.0
        e.control.content.shadow.blur_radius = 12
        e.control.update()
    
    def _build_content(self):
        if self.is_horizontal:
            return self._build_horizontal_layout()
        return self._build_vertical_layout()
    
    def _build_vertical_layout(self):
        badges = self._build_badges()
        
        return ft.Column(
            controls=[
                ft.Row(
                    controls=badges,
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                ) if badges else ft.Container(),
                
                ft.Container(
                    content=ft.Text(
                        self.category.icon,
                        size=48,
                        text_align=ft.TextAlign.CENTER,
                    ),
                    width=80,
                    height=80,
                    bgcolor=ft.colors.with_opacity(0.2, ft.colors.WHITE),
                    border_radius=ft.border_radius.all(40),
                    alignment=ft.alignment.center,
                    shadow=ft.BoxShadow(
                        spread_radius=1,
                        blur_radius=8,
                        color=ft.colors.with_opacity(0.3, ft.colors.BLACK),
                    ),
                ),
                
                ft.Text(
                    self.category.name,
                    size=18,
                    weight=ft.FontWeight.BOLD,
                    color=ft.colors.WHITE,
                    text_align=ft.TextAlign.CENTER,
                    max_lines=2,
                    overflow=ft.TextOverflow.ELLIPSIS,
                ),
                
                ft.Container(
                    content=ft.Text(
                        f"{self.category.product_count} محصول",
                        size=13,
                        color=ft.colors.with_opacity(0.9, ft.colors.WHITE),
                        text_align=ft.TextAlign.CENTER,
                        weight=ft.FontWeight.W_500,
                    ),
                    padding=ft.padding.symmetric(horizontal=12, vertical=6),
                    bgcolor=ft.colors.with_opacity(0.2, ft.colors.WHITE),
                    border_radius=ft.border_radius.all(12),
                ),
            ],
            alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=12,
        )
    
    def _build_horizontal_layout(self):
        badges = self._build_badges()
        
        return ft.Row(
            controls=[
                ft.Container(
                    content=ft.Text(
                        self.category.icon,
                        size=36,
                        text_align=ft.TextAlign.CENTER,
                    ),
                    width=70,
                    height=70,
                    bgcolor=ft.colors.with_opacity(0.2, ft.colors.WHITE),
                    border_radius=ft.border_radius.all(35),
                    alignment=ft.alignment.center,
                ),
                
                ft.Expanded(
                    child=ft.Column(
                        controls=[
                            ft.Row(
                                controls=[
                                    ft.Text(
                                        self.category.name,
                                        size=18,
                                        weight=ft.FontWeight.BOLD,
                                        color=ft.colors.WHITE,
                                        max_lines=1,
                                        overflow=ft.TextOverflow.ELLIPSIS,
                                    ),
                                    *badges,
                                ],
                                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                            ),
                            
                            ft.Text(
                                self.category.description,
                                size=13,
                                color=ft.colors.with_opacity(0.8, ft.colors.WHITE),
                                max_lines=2,
                                overflow=ft.TextOverflow.ELLIPSIS,
                            ),
                            
                            ft.Container(
                                content=ft.Text(
                                    f"{self.category.product_count} محصول موجود",
                                    size=12,
                                    color=ft.colors.with_opacity(0.9, ft.colors.WHITE),
                                    weight=ft.FontWeight.W_500,
                                ),
                                padding=ft.padding.symmetric(horizontal=10, vertical=4),
                                bgcolor=ft.colors.with_opacity(0.2, ft.colors.WHITE),
                                border_radius=ft.border_radius.all(10),
                                width=140,
                            ),
                        ],
                        alignment=ft.MainAxisAlignment.CENTER,
                        spacing=8,
                    ),
                ),
            ],
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=20,
        )
    
    def _build_badges(self):
        badges = []
        
        if self.category.is_featured:
            badges.append(
                ft.Container(
                    content=ft.Row(
                        controls=[
                            ft.Icon(
                                ft.icons.STAR,
                                color=ft.colors.AMBER_800,
                                size=14,
                            ),
                            ft.Text(
                                "ویژه",
                                size=10,
                                weight=ft.FontWeight.BOLD,
                                color=ft.colors.AMBER_800,
                            ),
                        ],
                        spacing=2,
                        alignment=ft.MainAxisAlignment.CENTER,
                    ),
                    padding=ft.padding.symmetric(horizontal=8, vertical=4),
                    bgcolor=ft.colors.AMBER_200,
                    border_radius=ft.border_radius.all(10),
                )
            )
        
        if self.show_trending and self.category.is_trending:
            badges.append(
                ft.Container(
                    content=ft.Row(
                        controls=[
                            ft.Icon(
                                ft.icons.TRENDING_UP,
                                color=ft.colors.GREEN_800,
                                size=14,
                            ),
                            ft.Text(
                                "ترند",
                                size=10,
                                weight=ft.FontWeight.BOLD,
                                color=ft.colors.GREEN_800,
                            ),
                        ],
                        spacing=2,
                        alignment=ft.MainAxisAlignment.CENTER,
                    ),
                    padding=ft.padding.symmetric(horizontal=8, vertical=4),
                    bgcolor=ft.colors.GREEN_200,
                    border_radius=ft.border_radius.all(10),
                )
            )
        
        return badges
