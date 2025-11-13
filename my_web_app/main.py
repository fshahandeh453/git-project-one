import flet as ft
import sys
import os

# اضافه کردن مسیر پروژه به Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from views.catalog import CatalogView
from views.wishlist import WishlistView
from views.product_detail import ProductDetailView
from models.category import CategoryManager
from models.product import ProductManager
from models.wishlist import WishlistManager
from utils.theme import FashionTheme
from utils.navigation import NavigationManager

def main(page: ft.Page):
    # تنظیمات صفحه
    page.title = "فروشگاه لباس زنانه مدرن"
    page.theme_mode = ft.ThemeMode.LIGHT
    page.theme = FashionTheme.get_theme()
    page.rtl = True  # راست به چپ برای فارسی
    page.scroll = ft.ScrollMode.AUTO
    page.padding = 0
    page.window_width = 1400
    page.window_height = 900
    page.bgcolor = ft.colors.PINK_50
    
    # مدیریت‌کننده‌ها
    category_manager = CategoryManager()
    product_manager = ProductManager()
    wishlist_manager = WishlistManager()
    nav_manager = NavigationManager(page)
    
    # صفحات
    def show_catalog():
        page.clean()
        catalog_view = CatalogView(
            page, 
            category_manager, 
            product_manager,
            nav_manager
        )
        page.add(catalog_view)
        page.update()
    
    def show_wishlist():
        page.clean()
        wishlist_view = WishlistView(
            page, 
            wishlist_manager,
            product_manager,
            nav_manager
        )
        page.add(wishlist_view)
        page.update()
    
    def show_product_detail(product):
        page.clean()
        detail_view = ProductDetailView(
            page,
            product,
            product_manager,
            wishlist_manager,
            nav_manager
        )
        page.add(detail_view)
        page.update()
    
    # تنظیم navigation
    nav_manager.set_routes({
        'catalog': show_catalog,
        'wishlist': show_wishlist,
        'product_detail': show_product_detail,
    })
    
    # شروع با صفحه کاتالوگ
    show_catalog()

if __name__ == "__main__":
    ft.app(target=main, view=ft.WEB_BROWSER, port=8080)
