import flet as ft
from models.category import CategoryManager, Category
from models.product import ProductManager, Product
from views.components.category_card import CategoryCard
from views.components.product_card import ProductCard
from views.components.breadcrumb import BreadcrumbWidget
from views.components.search_bar import SearchBar
from utils.theme import FashionTheme
from utils.constants import FashionConstants
from utils.navigation import NavigationManager
from typing import List, Optional

class CatalogView(ft.UserControl):
    """صفحه کاتالوگ لباس زنانه"""
    
    def __init__(self, page: ft.Page, category_manager: CategoryManager, 
                 product_manager: ProductManager, nav_manager: NavigationManager):
        super().__init__()
        self.page = page
        self.category_manager = category_manager
        self.product_manager = product_manager
        self.nav_manager = nav_manager
        self.current_category: Optional[Category] = None
        self.search_query = ""
        self.search_results: List[Category] = []
        self.view_mode = "categories"  # "categories" or "products"
        
        # Components
        self.search_bar = None
        self.breadcrumb_widget = None
        self.main_content = None
    
    def build(self):
        self._create_components()
        
        return ft.Column(
            controls=[
                self._build_app_bar(),
                self.search_bar,
                self.breadcrumb_widget,
                ft.Divider(height=1, color=ft.colors.PINK_100),
                self.main_content,
                self._build_footer(),
            ],
            spacing=0,
            expand=True,
        )
    
    def _create_components(self):
        self.search_bar = SearchBar(
            on_search=self._on_search,
            on_clear=self._on_search_clear,
            hint_text=FashionConstants.MESSAGES['search_placeholder'],
        )
        
        self.breadcrumb_widget = BreadcrumbWidget(
            breadcrumbs=[],
            on_click=self._on_breadcrumb_click,
        )
        
        self.main_content = ft.Column(
            controls=[],
            scroll=ft.ScrollMode.AUTO,
            expand=True,
        )
        
        self._load_initial_content()
    
    def _build_app_bar(self):
        return ft.Container(
            content=ft.Column(
                controls=[
                    ft.Row(
                        controls=[
                            ft.Row(
                                controls=[
                                    ft.Icon(
                                        ft.icons.STOREFRONT,
                                        color=ft.colors.WHITE,
                                        size=32,
                                    ),
                                    ft.Text(
                                        FashionConstants.STORE_NAME,
                                        size=28,
                                        weight=ft.FontWeight.BOLD,
                                        color=ft.colors.WHITE,
                                    ),
                                ],
                                spacing=12,
                            ),
                            ft.Row(
                                controls=[
                                    ft.IconButton(
                                        icon=ft.icons.FAVORITE_BORDER,
                                        icon_color=ft.colors.WHITE,
                                        tooltip="علاقه‌مندی‌ها",
                                        on_click=lambda _: self.nav_manager.navigate_to('wishlist'),
                                    ),
                                    ft.IconButton(
                                        icon=ft.icons.SHOPPING_BAG_OUTLINED,
                                        icon_color=ft.colors.WHITE,
                                        tooltip="سبد خرید",
                                        on_click=self._on_cart_click,
                                    ),
                                    ft.IconButton(
                                        icon=ft.icons.PERSON_OUTLINE,
                                        icon_color=ft.colors.WHITE,
                                        tooltip="پروفایل کاربری",
                                        on_click=self._on_profile_click,
                                    ),
                                ],
                            ),
                        ],
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    ),
                    
                    ft.Text(
                        "بهترین برندهای لباس زنانه با کیفیت و قیمت مناسب",
                        size=16,
                        color=ft.colors.with_opacity(0.9, ft.colors.WHITE),
                        text_align=ft.TextAlign.CENTER,
                    ),
                ],
                spacing=8,
            ),
            padding=ft.padding.symmetric(horizontal=24, vertical=20),
            gradient=ft.LinearGradient(
                begin=ft.alignment.top_left,
                end=ft.alignment.bottom_right,
                colors=[FashionTheme.PRIMARY_COLOR, FashionTheme.PRIMARY_DARK],
            ),
        )
    
    def _build_footer(self):
        return ft.Container(
            content=ft.Row(
                controls=[
                    ft.Text(
                        "© 2024 Fashion Store - فروشگاه لباس زنانه مدرن",
                        size=12,
                        color=ft.colors.GREY_600,
                        text_align=ft.TextAlign.CENTER,
                    ),
                ],
                alignment=ft.MainAxisAlignment.CENTER,
            ),
            padding=ft.padding.all(16),
            bgcolor=ft.colors.GREY_100,
        )
    
    def _load_initial_content(self):
        self._update_main_content()
    
    def _update_main_content(self):
        controls = []
        
        if self.search_query:
            controls.append(self._build_search_results())
        else:
            if self.view_mode == "categories":
                trending_section = self._build_trending_section()
                if trending_section:
                    controls.append(trending_section)
                
                featured_section = self._build_featured_section()
                if featured_section:
                    controls.append(featured_section)
                
                if self.current_category:
                    controls.append(self._build_children_categories())
                else:
                    controls.append(self._build_root_categories())
            else:  # products view
                controls.append(self._build_products_view())
        
        self.main_content.controls = controls
        self.main_content.update()
    
    def _build_trending_section(self):
        trending_categories = self.category_manager.get_trending_categories()
        
        if not trending_categories:
            return None
        
        trending_cards = []
        for category in trending_categories:
            card = CategoryCard(
                category=category,
                on_click=self._on_category_click,
                width=180,
                height=200,
                show_trending=True,
            )
            trending_cards.append(card)
        
        return ft.Container(
            content=ft.Column(
                controls=[
                    ft.Container(
                        content=ft.Row(
                            controls=[
                                ft.Icon(
                                    ft.icons.TRENDING_UP,
                                    color=ft.colors.ORANGE_600,
                                    size=28,
                                ),
                                ft.Text(
                                    FashionConstants.MESSAGES['trending_categories'],
                                    size=24,
                                    weight=ft.FontWeight.BOLD,
                                    color=ft.colors.GREY_800,
                                ),
                                ft.Container(
                                    content=ft.Text("🔥", size=20),
                                ),
                            ],
                            spacing=12,
                        ),
                        padding=ft.padding.symmetric(horizontal=20, vertical=16),
                    ),
                    ft.Container(
                        content=ft.Row(
                            controls=trending_cards,
                            scroll=ft.ScrollMode.AUTO,
                            spacing=12,
                        ),
                        padding=ft.padding.symmetric(horizontal=12),
                        height=220,
                    ),
                ],
            ),
            margin=ft.margin.only(bottom=20),
        )
    
    def _build_featured_section(self):
        featured_categories = self.category_manager.get_featured_categories()
        
        if not featured_categories:
            return None
        
        featured_cards = []
        for category in featured_categories:
            card = CategoryCard(
                category=category,
                on_click=self._on_category_click,
                width=180,
                height=200,
            )
            featured_cards.append(card)
        
        return ft.Container(
            content=ft.Column(
                controls=[
                    ft.Container(
                        content=ft.Row(
                            controls=[
                                ft.Icon(
                                    ft.icons.STAR,
                                    color=ft.colors.AMBER_600,
                                    size=28,
                                ),
                                ft.Text(
                                    FashionConstants.MESSAGES['featured_categories'],
                                    size=24,
                                    weight=ft.FontWeight.BOLD,
                                    color=ft.colors.GREY_800,
                                ),
                            ],
                            spacing=12,
                        ),
                        padding=ft.padding.symmetric(horizontal=20, vertical=16),
                    ),
                    ft.Container(
                        content=ft.Row(
                            controls=featured_cards,
                            scroll=ft.ScrollMode.AUTO,
                            spacing=12,
                        ),
                        padding=ft.padding.symmetric(horizontal=12),
                        height=220,
                    ),
                ],
            ),
            margin=ft.margin.only(bottom=20),
        )
    
    def _build_root_categories(self):
        root_categories = self.category_manager.get_root_categories()
        
        return self._build_categories_grid(
            categories=root_categories,
            title=FashionConstants.MESSAGES['all_categories'],
            icon=ft.icons.CATEGORY,
        )
    
    def _build_children_categories(self):
        if not self.current_category:
            return ft.Container()
        
        children = self.category_manager.get_children_categories(
            self.current_category.slug
        )
        
        if children:
            return self._build_categories_grid(
                categories=children,
                title=f"زیردسته‌های {self.current_category.name}",
                icon=ft.icons.SUBDIRECTORY_ARROW_LEFT,
            )
        else:
            # اگر زیردسته نداره، محصولات رو نشون بده
            self.view_mode = "products"
            return self._build_products_view()
    
    def _build_search_results(self):
        if not self.search_results:
            return self._build_empty_state(
                title=FashionConstants.MESSAGES['no_results'],
                description="کلمات کلیدی دیگری را امتحان کنید",
                icon=ft.icons.SEARCH_OFF,
            )
        
        return self._build_categories_grid(
            categories=self.search_results,
            title=f"نتایج جستجو برای \"{self.search_query}\"",
            icon=ft.icons.SEARCH,
        )
    
    def _build_categories_grid(self, categories: List[Category], title: str, icon):
        if not categories:
            return self._build_empty_state(
                title=FashionConstants.MESSAGES['no_categories'],
                description="لطفاً بعداً تلاش کنید",
                icon=ft.icons.CATEGORY_OUTLINED,
            )
        
        screen_width = self.page.window_width or 1400
        if screen_width > 1200:
            columns = 5
        elif screen_width > 900:
            columns = 4
        elif screen_width > 600:
            columns = 3
        else:
            columns = 2
        
        category_cards = []
        for category in categories:
            card = CategoryCard(
                category=category,
                on_click=self._on_category_click,
                width=220,
                height=240,
            )
            category_cards.append(card)
        
        rows = []
        for i in range(0, len(category_cards), columns):
            row_cards = category_cards[i:i+columns]
            while len(row_cards) < columns:
                row_cards.append(ft.Container())
            
            rows.append(
                ft.Row(
                    controls=row_cards,
                    alignment=ft.MainAxisAlignment.START,
                    spacing=12,
                )
            )
        
        return ft.Container(
            content=ft.Column(
                controls=[
                    ft.Container(
                        content=ft.Row(
                            controls=[
                                ft.Icon(
                                    icon,
                                    color=FashionTheme.PRIMARY_COLOR,
                                    size=28,
                                ),
                                ft.Text(
                                    title,
                                    size=24,
                                    weight=ft.FontWeight.BOLD,
                                    color=ft.colors.GREY_800,
                                ),
                            ],
                            spacing=12,
                        ),
                        padding=ft.padding.symmetric(horizontal=20, vertical=16),
                    ),
                    
                    ft.Column(
                        controls=rows,
                        spacing=12,
                    ),
                    
                    ft.Container(height=30),
                ],
            ),
            padding=ft.padding.symmetric(horizontal=12),
        )
    
    def _build_products_view(self):
        """نمایش محصولات یک دسته"""
        if not self.current_category:
            return ft.Container()
        
        products = self.product_manager.get_products_by_category(self.current_category.name)
        
        if not products:
            return self._build_empty_state(
                title="محصولی در این دسته یافت نشد",
                description="به زودی محصولات جدید اضافه خواهد شد",
                icon=ft.icons.INVENTORY_2_OUTLINED,
            )
        
        screen_width = self.page.window_width or 1400
        if screen_width > 1200:
            columns = 4
        elif screen_width > 900:
            columns = 3
        elif screen_width > 600:
            columns = 2
        else:
            columns = 1
        
        product_cards = []
        for product in products:
            card = ProductCard(
                product=product,
                on_click=self._on_product_click,
                on_add_to_cart=self._on_add_to_cart,
                on_add_to_wishlist=self._on_add_to_wishlist,
            )
            product_cards.append(card)
        
        rows = []
        for i in range(0, len(product_cards), columns):
            row_cards = product_cards[i:i+columns]
            while len(row_cards) < columns:
                row_cards.append(ft.Container())
            
            rows.append(
                ft.Row(
                    controls=row_cards,
                    alignment=ft.MainAxisAlignment.START,
                    spacing=16,
                )
            )
        
        return ft.Container(
            content=ft.Column(
                controls=[
                    ft.Container(
                        content=ft.Row(
                            controls=[
                                ft.IconButton(
                                    icon=ft.icons.ARROW_BACK,
                                    on_click=self._go_back_to_categories,
                                ),
                                ft.Icon(
                                    ft.icons.INVENTORY_2,
                                    color=FashionTheme.PRIMARY_COLOR,
                                    size=28,
                                ),
                                ft.Text(
                                    f"محصولات {self.current_category.name}",
                                    size=24,
                                    weight=ft.FontWeight.BOLD,
                                    color=ft.colors.GREY_800,
                                ),
                                ft.Text(
                                    f"({len(products)} محصول)",
                                    size=16,
                                    color=ft.colors.GREY_600,
                                ),
                            ],
                            spacing=12,
                        ),
                        padding=ft.padding.symmetric(horizontal=20, vertical=16),
                    ),
                    
                    ft.Column(
                        controls=rows,
                        spacing=16,
                    ),
                    
                    ft.Container(height=30),
                ],
            ),
            padding=ft.padding.symmetric(horizontal=12),
        )
    
    def _build_empty_state(self, title: str, description: str, icon):
        return ft.Container(
            content=ft.Column(
                controls=[
                    ft.Container(
                        content=ft.Icon(
                            icon,
                            size=100,
                            color=ft.colors.PINK_200,
                        ),
                        padding=ft.padding.all(20),
                        bgcolor=ft.colors.PINK_50,
                        border_radius=ft.border_radius.all(50),
                    ),
                    ft.Text(
                        title,
                        size=22,
                        weight=ft.FontWeight.BOLD,
                        color=ft.colors.GREY_600,
                        text_align=ft.TextAlign.CENTER,
                    ),
                    ft.Text(
                        description,
                        size=16,
                        color=ft.colors.GREY_500,
                        text_align=ft.TextAlign.CENTER,
                    ),
                    ft.ElevatedButton(
                        text="بازگشت به صفحه اصلی",
                        bgcolor=FashionTheme.PRIMARY_COLOR,
                        color=ft.colors.WHITE,
                        on_click=lambda _: self._reset_to_home(),
                    ),
                ],
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=20,
            ),
            padding=ft.padding.all(40),
            alignment=ft.alignment.center,
        )
    
    def _reset_to_home(self):
        self.current_category = None
        self.search_query = ""
        self.search_results = []
        self.view_mode = "categories"
        if self.search_bar:
            self.search_bar.clear_search()
        self._update_breadcrumb()
        self._update_main_content()
    
    def _go_back_to_categories(self, e):
        """بازگشت از حالت محصولات به دسته‌ها"""
        self.view_mode = "categories"
        self._update_main_content()
    
    # Event Handlers
    def _on_search(self, query: str):
        self.search_query = query.strip()
        
        if self.search_query:
            self.search_results = self.category_manager.search_categories(query)
        else:
            self.search_results = []
        
        self._update_breadcrumb()
        self._update_main_content()
    
    def _on_search_clear(self):
        self.search_query = ""
        self.search_results = []
        self._update_breadcrumb()
        self._update_main_content()
    
    def _on_category_click(self, category: Category):
        self.current_category = category
        self.search_query = ""
        self.search_results = []
        self.view_mode = "categories"
        
        if self.search_bar:
            self.search_bar.clear_search()
        
        self._update_breadcrumb()
        self._update_main_content()
        
        print(f"دسته انتخاب شده: {category.name}")
    
    def _on_product_click(self, product: Product):
        """کلیک روی محصول"""
        self.nav_manager.navigate_to('product_detail', product)
    
    def _on_breadcrumb_click(self, category_slug: str):
        if category_slug == "home":
            self.current_category = None
            self.view_mode = "categories"
        else:
            category = self.category_manager.get_category_by_slug(category_slug)
            if category:
                self.current_category = category
                self.view_mode = "categories"
        
        self._update_breadcrumb()
        self._update_main_content()
    
    def _on_add_to_cart(self, product: Product):
        print(f"اضافه شد به سبد: {product.name}")
        self.nav_manager.show_snackbar(FashionConstants.MESSAGES['added_to_cart'])
    
    def _on_add_to_wishlist(self, product: Product):
        print(f"اضافه شد به علاقه‌مندی‌ها: {product.name}")
        self.nav_manager.show_snackbar(FashionConstants.MESSAGES['added_to_wishlist'])
    
    def _on_cart_click(self, e):
        print("سبد خرید کلیک شد")
    
    def _on_profile_click(self, e):
        print("پروفایل کلیک شد")
    
    def _update_breadcrumb(self):
        if self.search_query:
            breadcrumbs = [
                {'name': 'جستجو', 'slug': 'search', 'url': '/search'}
            ]
        elif self.current_category:
            breadcrumbs = self.category_manager.get_breadcrumb(
                self.current_category.slug
            )
        else:
            breadcrumbs = []
        
        self.breadcrumb_widget.breadcrumbs = breadcrumbs
        self.breadcrumb_widget.update()
