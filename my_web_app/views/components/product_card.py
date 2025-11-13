import flet as ft
from models.product import Product, ProductStatus
from utils.theme import FashionTheme
from typing import Callable, Optional

class ProductCard(ft.UserControl):
    """کارت نمایش محصول"""
    
    def __init__(self, 
                 product: Product,
                 on_click: Optional[Callable] = None,
                 on_add_to_cart: Optional[Callable] = None,
                 on_add_to_wishlist: Optional[Callable] = None,
                 on_quick_view: Optional[Callable] = None):
        super().__init__()
        self.product = product
        self.on_click = on_click
        self.on_add_to_cart = on_add_to_cart
        self.on_add_to_wishlist = on_add_to_wishlist
        self.on_quick_view = on_quick_view
        self.is_hovered = False
    
    def build(self):
        return ft.Container(
            content=ft.Stack(
                controls=[
                    self._build_main_card(),
                    self._build_action_overlay(),
                    self._build_badges(),
                ],
            ),
            width=280,
            height=400,
            animate=ft.animation.Animation(300, ft.AnimationCurve.EASE_OUT),
            animate_scale=ft.animation.Animation(200, ft.AnimationCurve.EASE_OUT),
            on_hover=self._on_hover,
        )
    
    def _build_main_card(self):
        return ft.Container(
            content=ft.Column(
                controls=[
                    self._build_product_image(),
                    
                    ft.Container(
                        content=ft.Column(
                            controls=[
                                ft.Text(
                                    self.product.name,
                                    size=16,
                                    weight=ft.FontWeight.BOLD,
                                    color=ft.colors.GREY_800,
                                    max_lines=2,
                                    overflow=ft.TextOverflow.ELLIPSIS,
                                ),
                                
                                ft.Text(
                                    self.product.brand,
                                    size=14,
                                    color=ft.colors.GREY_600,
                                ),
                                
                                ft.Row(
                                    controls=[
                                        *[ft.Icon(
                                            ft.icons.STAR if i < int(self.product.rating) else 
                                            ft.icons.STAR_HALF if i < self.product.rating else 
                                            ft.icons.STAR_BORDER,
                                            color=ft.colors.AMBER,
                                            size=16,
                                        ) for i in range(5)],
                                        ft.Text(
                                            f"({self.product.review_count})",
                                            size=12,
                                            color=ft.colors.GREY_500,
                                        ),
                                    ],
                                    spacing=2,
                                ),
                                
                                self._build_price_section(),
                                self._build_stock_status(),
                            ],
                            spacing=8,
                        ),
                        padding=ft.padding.all(16),
                    ),
                ],
                spacing=0,
            ),
            bgcolor=ft.colors.WHITE,
            border_radius=ft.border_radius.all(16),
            shadow=ft.BoxShadow(
                spread_radius=1,
                blur_radius=8,
                color=ft.colors.with_opacity(0.1, ft.colors.BLACK),
                offset=ft.Offset(0, 4),
            ),
        )
    
    def _build_product_image(self):
        return ft.Container(
            content=ft.GestureDetector(
                content=ft.Container(
                    content=ft.Stack(
                        controls=[
                            ft.Container(
                                width=280,
                                height=200,
                                bgcolor=ft.colors.GREY_100,
                                border_radius=ft.border_radius.only(
                                    top_left=16, top_right=16
                                ),
                                content=ft.Icon(
                                    ft.icons.IMAGE,
                                    size=60,
                                    color=ft.colors.GREY_300,
                                ),
                                alignment=ft.alignment.center,
                            ),
                            
                            ft.Container(
                                content=ft.IconButton(
                                    icon=ft.icons.VISIBILITY,
                                    icon_color=ft.colors.WHITE,
                                    bgcolor=ft.colors.with_opacity(0.8, ft.colors.BLACK),
                                    tooltip="مشاهده سریع",
                                    on_click=lambda _: self.on_quick_view(self.product) if self.on_quick_view else None,
                                ),
                                right=8,
                                top=8,
                                animate_opacity=300,
                                opacity=0.0 if not self.is_hovered else 1.0,
                            ),
                        ],
                    ),
                ),
                on_tap=lambda _: self.on_click(self.product) if self.on_click else None,
                mouse_cursor=ft.MouseCursor.CLICK,
            ),
        )
    
    def _build_action_overlay(self):
        return ft.Container(
            content=ft.Row(
                controls=[
                    ft.ElevatedButton(
                        text="افزودن به سبد",
                        icon=ft.icons.SHOPPING_CART,
                        bgcolor=FashionTheme.PRIMARY_COLOR,
                        color=ft.colors.WHITE,
                        on_click=lambda _: self.on_add_to_cart(self.product) if self.on_add_to_cart else None,
                    ),
                    ft.IconButton(
                        icon=ft.icons.FAVORITE_BORDER,
                        icon_color=ft.colors.PINK_500,
                        bgcolor=ft.colors.WHITE,
                        tooltip="افزودن به علاقه‌مندی‌ها",
                        on_click=lambda _: self.on_add_to_wishlist(self.product) if self.on_add_to_wishlist else None,
                    ),
                ],
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            ),
            padding=ft.padding.all(16),
            bottom=0,
            left=0,
            right=0,
            height=70,
            bgcolor=ft.colors.with_opacity(0.95, ft.colors.WHITE),
            animate_opacity=300,
            opacity=0.0 if not self.is_hovered else 1.0,
        )
    
    def _build_badges(self):
        badges = []
        
        if self.product.is_on_sale and self.product.discount_percentage:
            badges.append(
                ft.Container(
                    content=ft.Text(
                        f"%{self.product.discount_percentage}",
                        size=12,
                        color=ft.colors.WHITE,
                        weight=ft.FontWeight.BOLD,
                    ),
                    padding=ft.padding.all(8),
                    bgcolor=ft.colors.RED_500,
                    border_radius=ft.border_radius.all(12),
                    top=12,
                    right=12,
                )
            )
        
        if "جدید" in self.product.tags:
            badges.append(
                ft.Container(
                    content=ft.Text(
                        "جدید",
                        size=10,
                        color=ft.colors.WHITE,
                        weight=ft.FontWeight.BOLD,
                    ),
                    padding=ft.padding.symmetric(horizontal=8, vertical=4),
                    bgcolor=ft.colors.GREEN_500,
                    border_radius=ft.border_radius.all(8),
                    top=12,
                    left=12,
                )
            )
        
        if self.product.status == ProductStatus.LIMITED:
            badges.append(
                ft.Container(
                    content=ft.Text(
                        "محدود",
                        size=10,
                        color=ft.colors.WHITE,
                        weight=ft.FontWeight.BOLD,
                    ),
                    padding=ft.padding.symmetric(horizontal=8, vertical=4),
                    bgcolor=ft.colors.ORANGE_500,
                    border_radius=ft.border_radius.all(8),
                    top=45,
                    left=12,
                )
            )
        
        return ft.Stack(controls=badges) if badges else ft.Container()
    
    def _build_price_section(self):
        price_controls = []
        
        if self.product.is_on_sale:
            price_controls.append(
                ft.Text(
                    f"{self.product.base_price:,.0f}",
                    size=14,
                    color=ft.colors.GREY_500,
                    decoration=ft.TextDecoration.LINE_THROUGH,
                )
            )
            
            price_controls.append(
                ft.Text(
                    f"{self.product.current_price:,.0f} {self.product.currency}",
                    size=18,
                    weight=ft.FontWeight.BOLD,
                    color=ft.colors.RED_600,
                )
            )
        else:
            price_controls.append(
                ft.Text(
                    f"{self.product.current_price:,.0f} {self.product.currency}",
                    size=18,
                    weight=ft.FontWeight.BOLD,
                    color=ft.colors.GREY_800,
                )
            )
        
        return ft.Column(
            controls=price_controls,
            horizontal_alignment=ft.CrossAxisAlignment.START,
            spacing=4,
        )
    
    def _build_stock_status(self):
        if self.product.status == ProductStatus.AVAILABLE:
            return ft.Row(
                controls=[
                    ft.Icon(ft.icons.CHECK_CIRCLE, color=ft.colors.GREEN_500, size=16),
                    ft.Text("موجود", size=12, color=ft.colors.GREEN_600),
                ],
                spacing=4,
            )
        elif self.product.status == ProductStatus.LIMITED:
            return ft.Row(
                controls=[
                    ft.Icon(ft.icons.WARNING, color=ft.colors.ORANGE_500, size=16),
                    ft.Text(f"تنها {self.product.total_stock} عدد", 
                           size=12, color=ft.colors.ORANGE_600),
                ],
                spacing=4,
            )
        else:
            return ft.Row(
                controls=[
                    ft.Icon(ft.icons.CANCEL, color=ft.colors.RED_500, size=16),
                    ft.Text("ناموجود", size=12, color=ft.colors.RED_600),
                ],
                spacing=4,
            )
    
    def _on_hover(self, e):
        self.is_hovered = e.data == "true"
        
        if self.is_hovered:
            e.control.scale = 1.02
            e.control.shadow = ft.BoxShadow(
                spread_radius=2,
                blur_radius=15,
                color=ft.colors.with_opacity(0.2, ft.colors.BLACK),
                offset=ft.Offset(0, 8),
            )
        else:
            e.control.scale = 1.0
            e.control.shadow = ft.BoxShadow(
                spread_radius=1,
                blur_radius=8,
                color=ft.colors.with_opacity(0.1, ft.colors.BLACK),
                offset=ft.Offset(0, 4),
            )
        
        self.update()
