import flet as ft
from typing import Dict, Callable, Any, List

class NavigationManager:
    """مدیریت navigation بین صفحات"""
    
    def __init__(self, page: ft.Page):
        self.page = page
        self.routes: Dict[str, Callable] = {}
        self.history: List[str] = []
    
    def set_routes(self, routes: Dict[str, Callable]):
        """تنظیم routes"""
        self.routes = routes
    
    def navigate_to(self, route: str, params: Any = None):
        """رفتن به صفحه جدید"""
        if route in self.routes:
            self.history.append(route)
            if params:
                self.routes[route](params)
            else:
                self.routes[route]()
    
    def go_back(self):
        """بازگشت به صفحه قبل"""
        if len(self.history) > 1:
            self.history.pop()  # حذف صفحه فعلی
            previous_route = self.history[-1]
            if previous_route in self.routes:
                self.routes[previous_route]()
    
    def show_snackbar(self, message: str, color=ft.colors.GREEN_400):
        """نمایش پیام"""
        snackbar = ft.SnackBar(
            content=ft.Text(message, color=ft.colors.WHITE),
            bgcolor=color,
            duration=3000,
        )
        self.page.snack_bar = snackbar
        snackbar.open = True
        self.page.update()
