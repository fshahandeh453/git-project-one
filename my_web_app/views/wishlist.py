import flet as ft
from models.wishlist import WishlistManager, WishlistItem, ProductStatus
from models.product import ProductManager
from views.components.wishlist_card import WishlistItemCard
from utils.theme import FashionTheme
from utils.constants import FashionConstants
from utils.navigation import NavigationManager
from typing import List, Optional

class WishlistView(ft.UserControl):
    """صفحه علاقه‌مندی‌های لباس زنانه"""
    
    def __init__(self, page: ft.Page, wishlist_manager: WishlistManager, 
                 product_manager: ProductManager, nav_manager: NavigationManager):
        super().__init__()
        self.page = page
        self.wishlist_manager = wishlist_manager
        self.product_manager = product_manager
        self.nav_manager = nav_manager
        self.search_query = ""
        self.selected_category = "همه"
        self.selected_status = "همه"
        self.sort_option = "جدیدترین"
        
        # Components
        self.search_bar = None
        self.filter_chips = None
        self.sort_dropdown = None
        self.items_container = None
        
    def build(self):
        self._create_components()
        
        return ft.Column(
            controls=[
                self._build_header(),
                self._build_stats(),
                self._build_filters(),
                ft.Divider(color=ft.colors.PINK_100),
                self.items_container,
            ],
            spacing=0,
            expand=True,
        )
    
    def _create_components(self):
        self.search_bar = ft.TextField(
            hint_text="جستجو در علاقه‌مندی‌ها...",
            prefix_icon=ft.icons.SEARCH,
            border_radius=ft.border_radius.all(20),
            bgcolor=ft.colors.WHITE,
            on_change=self._on_search,
            expand=True,
        )
        
        self.items_container = ft.Column(
            controls=[],
            scroll=ft.ScrollMode.AUTO,
            expand=True,
        )
        
        self._update_items()
    
    def _build_header(self):
        return ft.Container(
            content=ft.Row(
                controls=[
                    ft.Row(
                        controls=[
                            ft.IconButton(
                                icon=ft.icons.ARROW_BACK,
                                on_click=lambda _: self.nav_manager.navigate_to('catalog'),
                            ),
                            ft.Icon(
                                ft.icons.FAVORITE,
                                color=ft.colors.PINK_500,
                                size=32,
                            ),
                            ft.Text(
                                "علاقه‌مندی‌های من",
                                size=28,
                                weight=ft.FontWeight.BOLD,
                                color=ft.colors.GREY_800,
                            ),
                        ],
                        spacing=12,
                    ),
                    ft.Row(
                        controls=[
                            ft.IconButton(
                                icon=ft.icons.SHARE,
                                tooltip="اشتراک‌گذاری لیست",
                                on_click=self._share_wishlist,
                            ),
                            ft.IconButton(
                                icon=ft.icons.CLEAR_ALL,
                                tooltip="پاک کردن همه",
                                on_click=self._clear_all_confirmation,
                            ),
                        ],
                    ),
                ],
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            ),
            padding=ft.padding.symmetric(horizontal=20, vertical=16),
            bgcolor=ft.colors.PINK_50,
        )
    
    def _build_stats(self):
        total_items = len(self.wishlist_manager.get_all_items())
        available_items = len(self.wishlist_manager.get_available_items())
        sale_items = len(self.wishlist_manager.get_sale_items())
        
        return ft.Container(
            content=ft.Row(
                controls=[
                    self._build_stat_card("کل آیتم‌ها", str(total_items), ft.icons.LIST, ft.colors.BLUE_400),
                    self._build_stat_card("موجود", str(available_items), ft.icons.CHECK_CIRCLE, ft.colors.GREEN_400),
                    self._build_stat_card("حراجی", str(sale_items), ft.icons.PERCENT, ft.colors.RED_400),
                ],
                alignment=ft.MainAxisAlignment.SPACE_EVENLY,
            ),
            padding=ft.padding.all(16),
            bgcolor=ft.colors.WHITE,
        )
    
    def _build_stat_card(self, title: str, value: str, icon, color):
        return ft.Container(
            content=ft.Column(
                controls=[
                    ft.Icon(icon, color=color, size=24),
                    ft.Text(
                        value,
                        size=24,
                        weight=ft.FontWeight.BOLD,
                        color=ft.colors.GREY_800,
                        text_align=ft.TextAlign.CENTER,
                    ),
                    ft.Text(
                        title,
                        size=12,
                        color=ft.colors.GREY_600,
                        text_align=ft.TextAlign.CENTER,
                    ),
                ],
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=4,
            ),
            width=100,
            padding=ft.padding.all(12),
            bgcolor=ft.colors.GREY_50,
            border_radius=ft.border_radius.all(12),
        )
    
    def _build_filters(self):
        categories = ["همه"] + self.wishlist_manager.get_categories()
        category_chips = []
        for category in categories:
            is_selected = category == self.selected_category
            category_chips.append(
                ft.FilterChip(
                    label=ft.Text(category),
                    selected=is_selected,
                    on_click=lambda e, cat=category: self._filter_by_category(cat),
                    bgcolor=FashionTheme.PRIMARY_COLOR if is_selected else ft.colors.GREY_100,
                    selected_color=ft.colors.WHITE,
                )
            )
        
        statuses = ["همه", "موجود", "ناموجود", "محدود"]
        status_chips = []
        for status in statuses:
            is_selected = status == self.selected_status
            status_chips.append(
                ft.FilterChip(
                    label=ft.Text(status),
                    selected=is_selected,
                    on_click=lambda e, stat=status: self._filter_by_status(stat),
                    bgcolor=FashionTheme.SECONDARY_COLOR if is_selected else ft.colors.GREY_100,
                    selected_color=ft.colors.WHITE,
                )
            )
        
        return ft.Container(
            content=ft.Column(
                controls=[
                    ft.Row(
                        controls=[
                            ft.Expanded(child=self.search_bar, flex=3),
                            ft.Dropdown(
                                width=200,
                                options=[
                                    ft.dropdown.Option("جدیدترین"),
                                    ft.dropdown.Option("قدیمی‌ترین"),
                                    ft.dropdown.Option("گران‌ترین"),
                                    ft.dropdown.Option("ارزان‌ترین"),
                                    ft.dropdown.Option("بیشترین تخفیف"),
                                    ft.dropdown.Option("بالاترین امتیاز"),
                                ],
                                value=self.sort_option,
                                on_change=self._on_sort_change,
                                bgcolor=ft.colors.WHITE,
                                border_radius=ft.border_radius.all(12),
                            ),
                        ],
                        spacing=16,
                    ),
                    
                    ft.Text("دسته‌بندی:", size=14, weight=ft.FontWeight.BOLD, color=ft.colors.GREY_700),
                    ft.Wrap(
                        controls=category_chips,
                        spacing=8,
                        run_spacing=8,
                    ),
                    
                    ft.Text("وضعیت:", size=14, weight=ft.FontWeight.BOLD, color=ft.colors.GREY_700),
                    ft.Wrap(
                        controls=status_chips,
                        spacing=8,
                        run_spacing=8,
                    ),
                ],
                spacing=12,
            ),
            padding=ft.padding.all(20),
            bgcolor=ft.colors.WHITE,
        )
    
    def _update_items(self):
        items = self.wishlist_manager.get_all_items()
        
        if self.search_query:
            items = self.wishlist_manager.search_items(self.search_query)
        
        if self.selected_category != "همه":
            items = [item for item in items if item.category == self.selected_category]
        
        if self.selected_status != "همه":
            status_map = {
                "موجود": ProductStatus.AVAILABLE,
                "ناموجود": ProductStatus.OUT_OF_STOCK,
                "محدود": ProductStatus.LIMITED,
            }
            if self.selected_status in status_map:
                items = [item for item in items if item.status == status_map[self.selected_status]]
        
        items = self._sort_items(items)
        
        if not items:
            self.items_container.controls = [self._build_empty_state()]
        else:
            item_cards = []
            for item in items:
                card = WishlistItemCard(
                    item=item,
                    on_remove=self._remove_item,
                    on_add_to_cart=self._add_to_cart,
                    on_view_product=self._view_product,
                )
                item_cards.append(card)
            
            self.items_container.controls = item_cards
        
        self.items_container.update()
    
    def _sort_items(self, items: List[WishlistItem]) -> List[WishlistItem]:
        sort_functions = {
            "جدیدترین": lambda x: x.date_added,
            "قدیمی‌ترین": lambda x: x.date_added,
            "گران‌ترین": lambda x: x.current_price,
            "ارزان‌ترین": lambda x: x.current_price,
            "بیشترین تخفیف": lambda x: x.discount_percentage or 0,
            "بالاترین امتیاز": lambda x: x.rating,
        }
        
        reverse_sort = {
            "جدیدترین": True,
            "گران‌ترین": True,
            "بیشترین تخفیف": True,
            "بالاترین امتیاز": True,
        }
        
        if self.sort_option in sort_functions:
            return sorted(
                items,
                key=sort_functions[self.sort_option],
                reverse=reverse_sort.get(self.sort_option, False)
            )
        
        return items
    
    def _build_empty_state(self):
        return ft.Container(
            content=ft.Column(
                controls=[
                    ft.Icon(
                        ft.icons.FAVORITE_BORDER,
                        size=80,
                        color=ft.colors.PINK_200,
                    ),
                    ft.Text(
                        FashionConstants.MESSAGES['wishlist_empty'],
                        size=20,
                        weight=ft.FontWeight.BOLD,
                        color=ft.colors.GREY_600,
                        text_align=ft.TextAlign.CENTER,
                    ),
                    ft.Text(
                        "لباس‌های مورد علاقه‌تان را اضافه کنید",
                        size=14,
                        color=ft.colors.GREY_500,
                        text_align=ft.TextAlign.CENTER,
                    ),
                    ft.ElevatedButton(
                        text="مشاهده لباس‌ها",
                        icon=ft.icons.SHOPPING_BAG,
                        bgcolor=FashionTheme.PRIMARY_COLOR,
                        color=ft.colors.WHITE,
                        on_click=lambda _: self.nav_manager.navigate_to('catalog'),
                    ),
                ],
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=16,
            ),
            padding=ft.padding.all(40),
            alignment=ft.alignment.center,
        )
    
    # Event Handlers
    def _on_search(self, e):
        self.search_query = e.control.value
        self._update_items()
    
    def _on_sort_change(self, e):
        self.sort_option = e.control.value
        self._update_items()
    
    def _filter_by_category(self, category: str):
        self.selected_category = category
        self._update_items()
    
    def _filter_by_status(self, status: str):
        self.selected_status = status
        self._update_items()
    
    def _remove_item(self, item_id: str):
        if self.wishlist_manager.remove_item(item_id):
            self._update_items()
            self.nav_manager.show_snackbar(FashionConstants.MESSAGES['removed_from_wishlist'])
    
    def _add_to_cart(self, item: WishlistItem):
        print(f"اضافه شد به سبد: {item.product_name}")
        self.nav_manager.show_snackbar(FashionConstants.MESSAGES['added_to_cart'])
    
    def _view_product(self, item: WishlistItem):
        product = self.product_manager.get_product_by_id(item.product_id)
        if product:
            self.nav_manager.navigate_to('product_detail', product)
    
    def _share_wishlist(self, e):
        print("اشتراک‌گذاری لیست علاقه‌مندی‌ها")
    
    def _clear_all_confirmation(self, e):
        print("تأیید پاک کردن همه آیتم‌ها")
