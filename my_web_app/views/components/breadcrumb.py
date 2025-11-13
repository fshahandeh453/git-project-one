# views/components/breadcrumb.py
import flet as ft
from typing import List, Dict, Callable, Optional

class BreadcrumbWidget(ft.UserControl):
    def __init__(self, 
                 breadcrumbs: List[Dict[str, str]],
                 on_click: Optional[Callable] = None):
        super().__init__()
        self.breadcrumbs = breadcrumbs
        self.on_click = on_click
    
    def build(self):
        if not self.breadcrumbs:
            return ft.Container()
        
        breadcrumb_items = []
        
        breadcrumb_items.append(
            ft.Container(
                content=ft.Icon(
                    ft.icons.HOME,
                    size=18,
                    color=ft.colors.PINK_600,
                ),
                padding=ft.padding.all(8),
                bgcolor=ft.colors.PINK_50,
                border_radius=ft.border_radius.all(8),
            )
        )
        
        for i, breadcrumb in enumerate(self.breadcrumbs):
            is_last = i == len(self.breadcrumbs) - 1
            
            text_widget = ft.Container(
                content=ft.Text(
                    breadcrumb['name'],
                    size=14,
                    color=ft.colors.GREY_800 if is_last else ft.colors.PINK_600,
                    weight=ft.FontWeight.BOLD if is_last else ft.FontWeight.W_500,
                ),
                padding=ft.padding.symmetric(horizontal=12, vertical=8),
                bgcolor=ft.colors.WHITE if is_last else ft.colors.PINK_50,
                border_radius=ft.border_radius.all(8),
                border=ft.border.all(
                    2, ft.colors.PINK_200 if is_last else ft.colors.PINK_100
                ),
            )
            
            if not is_last and self.on_click:
                text_widget = ft.GestureDetector(
                    content=text_widget,
                    on_tap=lambda _, slug=breadcrumb['slug']: self.on_click(slug),
                    mouse_cursor=ft.MouseCursor.CLICK,
                )
            
            breadcrumb_items.append(text_widget)
            
            if not is_last:
                breadcrumb_items.append(
                    ft.Icon(
                        ft.icons.ARROW_FORWARD_IOS,
                        size=14,
                        color=ft.colors.PINK_400,
                    )
                )
        
        return ft.Container(
            content=ft.Row(
                controls=breadcrumb_items,
                spacing=12,
                scroll=ft.ScrollMode.AUTO,
            ),
            padding=ft.padding.symmetric(horizontal=20, vertical=16),
            margin=ft.margin.symmetric(horizontal=16, vertical=12),
            bgcolor=ft.colors.WHITE,
            border_radius=ft.border_radius.all(12),
            shadow=ft.BoxShadow(
                spread_radius=1,
                blur_radius=8,
                color=ft.colors.with_opacity(0.1, ft.colors.PINK_300),
                offset=ft.Offset(0, 2),
            ),
        )

# views/components/search_bar.py
import flet as ft
from typing import Callable, Optional

class SearchBar(ft.UserControl):
    def __init__(self, 
                 on_search: Optional[Callable] = None,
                 on_clear: Optional[Callable] = None,
                 hint_text: str = "جستجو در لباس‌های زنانه..."):
        super().__init__()
        self.on_search = on_search
        self.on_clear = on_clear
        self.hint_text = hint_text
        self.search_field = None
        self.current_query = ""
    
    def build(self):
        self.search_field = ft.TextField(
            hint_text=self.hint_text,
            hint_style=ft.TextStyle(color=ft.colors.PINK_300),
            prefix_icon=ft.icons.SEARCH,
            suffix_icon=ft.icons.CLEAR if self.current_query else None,
            border_radius=ft.border_radius.all(20),
            bgcolor=ft.colors.WHITE,
            border_color=ft.colors.PINK_200,
            focused_border_color=ft.colors.PINK_500,
            cursor_color=ft.colors.PINK_500,
            selection_color=ft.colors.PINK_100,
            content_padding=ft.padding.symmetric(horizontal=20, vertical=16),
            text_style=ft.TextStyle(
                color=ft.colors.GREY_800,
                size=15,
            ),
            on_change=self._on_search_change,
            on_submit=self._on_search_submit,
        )
        
        return ft.Container(
            content=self.search_field,
            margin=ft.margin.symmetric(horizontal=16, vertical=12),
            shadow=ft.BoxShadow(
                spread_radius=1,
                blur_radius=8,
                color=ft.colors.with_opacity(0.1, ft.colors.PINK_300),
                offset=ft.Offset(0, 2),
            ),
        )
    
    def _on_search_change(self, e):
        self.current_query = e.control.value
        e.control.suffix_icon = ft.icons.CLEAR if self.current_query else None
        e.control.update()
        
        if self.on_search:
            self.on_search(self.current_query)
    
    def _on_search_submit(self, e):
        if self.on_search:
            self.on_search(self.current_query)
    
    def clear_search(self):
        if self.search_field:
            self.search_field.value = ""
            self.current_query = ""
            self.search_field.suffix_icon = None
            if self.on_clear:
                self.on_clear()
            self.search_field.update()
