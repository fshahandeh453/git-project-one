import flet as ft
from models.wishlist import WishlistItem, ProductStatus, PriceChangeType
from utils.theme import FashionTheme
from typing import Callable, Optional

class WishlistItemCard(ft.UserControl):
    """کارت آیتم علاقه‌مندی"""
    
    def __init__(self, 
                 item: WishlistItem,
                 on_remove: Optional[Callable] = None,
                 on_add_to_cart: Optional[Callable] = None,
                 on_view_product: Optional[Callable] = None):
        super().__init__()
        self.item = item
        self.on_remove = on_remove
        self.on_add_to_cart = on_add_to_cart
        self.on_view_product = on_view_product
    
    def build(self):
        return ft.Container(
            content=ft.Row(
                controls=[
                    self._build_product_image(),
                    ft.Expanded(
                        child=self._build_product_info(),
                        flex=3,
                    ),
                    self._build_price_and_actions(),
                ],
                spacing=16,
            ),
            padding=ft.padding.all(20),
            margin=ft.margin.symmetric(horizontal=16, vertical=8),
            bgcolor=ft.colors.WHITE,
            border_radius=ft.border_radius.all(16),
            shadow=ft.BoxShadow(
                spread_radius=1,
                blur_radius=8,
                color=ft.colors.with_opacity(0.1, FashionTheme.CARD_SHADOW),
                offset=ft.Offset(0, 4),
            ),
            animate=ft.animation.Animation(300, ft.AnimationCurve.EASE_OUT),
        )
    
    def _build_product_image(self):
        status_overlay = None
        if self.item.status != ProductStatus.AVAILABLE:
            overlay_color = {
                ProductStatus.OUT_OF_STOCK: ft.colors.RED_400,
                ProductStatus.LIMITED: ft.colors.ORANGE_400,
                ProductStatus.COMING_SOON: ft.colors.BLUE_400,
            }.get(self.item.status, ft.colors.GREY_400)
            
            status_overlay = ft.Container(
                content=ft.Text(
                    self.item.status.value,
                    size=12,
                    color=ft.colors.WHITE,
                    weight=ft.FontWeight.BOLD,
                    text_align=ft.TextAlign.CENTER,
                ),
                padding=ft.padding.symmetric(horizontal=8, vertical=4),
                bgcolor=overlay_color,
                border_radius=ft.border_radius.all(8),
                top=8,
                right=8,
            )
        
        discount_badge = None
        if self.item.discount_percentage:
            discount_badge = ft.Container(
                content=ft.Text(
                    f"%{self.item.discount_percentage}",
                    size=14,
                    color=ft.colors.WHITE,
                    weight=ft.FontWeight.BOLD,
                ),
                padding=ft.padding.all(8),
                bgcolor=ft.colors.RED_500,
                border_radius=ft.border_radius.all(20),
                top=8,
                left=8,
            )
        
        return ft.Container(
            content=ft.Stack(
                controls=[
                    ft.Container(
                        width=120,
                        height=140,
                        bgcolor=ft.colors.GREY_200,
                        border_radius=ft.border_radius.all(12),
                        content=ft.Icon(
                            ft.icons.IMAGE,
                            size=40,
                            color=ft.colors.GREY_400,
                        ),
                        alignment=ft.alignment.center,
                    ),
                    status_overlay if status_overlay else ft.Container(),
                    discount_badge if discount_badge else ft.Container(),
                ],
            ),
            width=120,
            height=140,
        )
    
    def _build_product_info(self):
        price_change_widget = None
        if self.item.price_change_type != PriceChangeType.UNCHANGED:
            change_color = ft.colors.GREEN_500 if self.item.price_change_type == PriceChangeType.DECREASED else ft.colors.RED_500
            change_icon = ft.icons.ARROW_DOWNWARD if self.item.price_change_type == PriceChangeType.DECREASED else ft.icons.ARROW_UPWARD
            
            price_change_widget = ft.Row(
                controls=[
                    ft.Icon(
                        change_icon,
                        size=16,
                        color=change_color,
                    ),
                    ft.Text(
                        f"{self.item.price_change_amount:,.0f} تومان",
                        size=12,
                        color=change_color,
                        weight=ft.FontWeight.BOLD,
                    ),
                ],
                spacing=4,
            )
        
        return ft.Column(
            controls=[
                ft.Text(
                    self.item.product_name,
                    size=18,
                    weight=ft.FontWeight.BOLD,
                    color=ft.colors.GREY_800,
                    max_lines=2,
                    overflow=ft.TextOverflow.ELLIPSIS,
                ),
                
                ft.Row(
                    controls=[
                        ft.Container(
                            content=ft.Text(
                                self.item.brand,
                                size=12,
                                color=ft.colors.WHITE,
                                weight=ft.FontWeight.BOLD,
                            ),
                            padding=ft.padding.symmetric(horizontal=8, vertical=4),
                            bgcolor=FashionTheme.PRIMARY_COLOR,
                            border_radius=ft.border_radius.all(8),
                        ),
                        ft.Text(
                            self.item.category,
                            size=12,
                            color=ft.colors.GREY_600,
                        ),
                    ],
                    spacing=8,
                ),
                
                ft.Row(
                    controls=[
                        ft.Icon(ft.icons.STAR, color=ft.colors.AMBER, size=16),
                        ft.Text(
                            f"{self.item.rating}",
                            size=12,
                            color=ft.colors.GREY_700,
                            weight=ft.FontWeight.BOLD,
                        ),
                        ft.Text(
                            f"({self.item.review_count} نظر)",
                            size=12,
                            color=ft.colors.GREY_500,
                        ),
                    ],
                    spacing=4,
                ),
                
                ft.Wrap(
                    controls=[
                        *[ft.Container(
                            content=ft.Text(color, size=10),
                            padding=ft.padding.symmetric(horizontal=6, vertical=2),
                            bgcolor=ft.colors.GREY_200,
                            border_radius=ft.border_radius.all(6),
                        ) for color in self.item.colors_available[:3]],
                        
                        *[ft.Container(
                            content=ft.Text(size, size=10),
                            padding=ft.padding.symmetric(horizontal=6, vertical=2),
                            bgcolor=ft.colors.BLUE_100,
                            border_radius=ft.border_radius.all(6),
                        ) for size in self.item.sizes_available[:3]],
                    ],
                    spacing=4,
                    run_spacing=4,
                ),
                
                price_change_widget if price_change_widget else ft.Container(),
            ],
            spacing=8,
            alignment=ft.MainAxisAlignment.START,
        )
    
    def _build_price_and_actions(self):
        price_widgets = []
        
        if self.item.status != ProductStatus.OUT_OF_STOCK:
            if self.item.discount_percentage:
                price_widgets.extend([
                    ft.Text(
                        f"{self.item.original_price:,.0f}",
                        size=14,
                        color=ft.colors.GREY_500,
                        decoration=ft.TextDecoration.LINE_THROUGH,
                    ),
                    ft.Text(
                        f"{self.item.current_price:,.0f} تومان",
                        size=18,
                        color=ft.colors.RED_500,
                        weight=ft.FontWeight.BOLD,
                    ),
                ])
            else:
                price_widgets.append(
                    ft.Text(
                        f"{self.item.current_price:,.0f} تومان",
                        size=18,
                        color=ft.colors.GREY_800,
                        weight=ft.FontWeight.BOLD,
                    )
                )
        else:
            price_widgets.append(
                ft.Text(
                    "ناموجود",
                    size=16,
                    color=ft.colors.RED_500,
                    weight=ft.FontWeight.BOLD,
                )
            )
        
        action_buttons = []
        
        if self.item.status == ProductStatus.AVAILABLE:
            action_buttons.append(
                ft.ElevatedButton(
                    text="افزودن به سبد",
                    icon=ft.icons.SHOPPING_CART_OUTLINED,
                    bgcolor=FashionTheme.PRIMARY_COLOR,
                    color=ft.colors.WHITE,
                    on_click=lambda _: self.on_add_to_cart(self.item) if self.on_add_to_cart else None,
                )
            )
        elif self.item.status == ProductStatus.OUT_OF_STOCK:
            action_buttons.append(
                ft.ElevatedButton(
                    text="اطلاع موجودی",
                    icon=ft.icons.NOTIFICATIONS_OUTLINED,
                    bgcolor=ft.colors.ORANGE_400,
                    color=ft.colors.WHITE,
                    on_click=lambda _: self._notify_availability(),
                )
            )
        
        action_buttons.extend([
            ft.OutlinedButton(
                text="مشاهده",
                icon=ft.icons.VISIBILITY_OUTLINED,
                on_click=lambda _: self.on_view_product(self.item) if self.on_view_product else None,
            ),
            ft.IconButton(
                icon=ft.icons.DELETE_OUTLINE,
                icon_color=ft.colors.RED_400,
                tooltip="حذف از علاقه‌مندی‌ها",
                on_click=lambda _: self.on_remove(self.item.id) if self.on_remove else None,
            ),
        ])
        
        return ft.Column(
            controls=[
                ft.Column(
                    controls=price_widgets,
                    alignment=ft.MainAxisAlignment.END,
                    horizontal_alignment=ft.CrossAxisAlignment.END,
                    spacing=4,
                ),
                
                ft.Container(height=16),
                
                ft.Column(
                    controls=action_buttons,
                    spacing=8,
                ),
            ],
            horizontal_alignment=ft.CrossAxisAlignment.END,
            spacing=8,
        )
    
    def _notify_availability(self):
        print(f"درخواست اطلاع‌رسانی برای: {self.item.product_name}")
