import flet as ft
import re  # برای اعتبارسنجی شماره تلفن
import random  # برای ایجاد شناسه تصادفی محصولات


class DigiKalaApp:
    def __init__(self, page: ft.Page):
        self.page = page

        # تنظیمات صفحه
        page.title = "فروشگاه اینترنتی نامی کالا"
        page.window_width = 1200
        page.window_height = 800
        page.padding = 0
        page.bgcolor = ft.Colors.WHITE

        # ذخیره اطلاعات کاربر
        self.user_data = {"first_name": "", "last_name": "", "phone": ""}
        
        # لیست محصولات
        self.products = []
        
        # محتوای اصلی صفحه
        self.main_content = ft.Container(
            content=ft.Column(
                [
                    ft.Text(
                        "محتوای اصلی بعداً اینجا قرار خواهد گرفت",
                        size=20,
                        text_align=ft.TextAlign.CENTER,
                    ),
                ],
                alignment=ft.MainAxisAlignment.START,
                scroll=ft.ScrollMode.AUTO,
            ),
            padding=ft.padding.only(top=20, left=20, right=20),
            alignment=ft.alignment.top_center,
            expand=True,
        )

        # ساخت UI
        self.build_ui()

    def build_ui(self):
        layout = ft.Column(
            [
                self.build_top_navbar(),
                self.main_content,
            ],
            spacing=0,
        )
        self.page.add(layout)

    def build_top_navbar(self):
        # لوگو
        logo = ft.Container(
            content=ft.Image(
                src="https://dkstatics-public.digikala.com/digikala-logo.png",
                width=120,
                height=40,
                fit=ft.ImageFit.CONTAIN,
            ),
            margin=ft.padding.only(left=10, right=10),
        )

        # باکس جستجو
        search_box = ft.Container(
            content=ft.Row(
                [
                    ft.Icon(ft.Icons.SEARCH, color=ft.Colors.BLACK54, size=20),
                    ft.TextField(
                        hint_text="جستجو در نامی کالا...",
                        border=ft.InputBorder.NONE,
                        expand=True,
                        text_align=ft.TextAlign.RIGHT,
                    ),
                ],
                alignment=ft.MainAxisAlignment.START,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
            ),
            border_radius=8,
            bgcolor=ft.Colors.BLACK12,
            padding=ft.padding.symmetric(horizontal=10, vertical=5),
            expand=True,
        )

        # دکمه ورود
        login_btn = ft.IconButton(
            icon=ft.Icons.PERSON,
            tooltip="ورود به حساب کاربری",
            on_click=self.login_button_clicked,
        )

        # سبد خرید
        cart_btn = ft.IconButton(
            icon=ft.Icons.SHOPPING_CART_OUTLINED, 
            tooltip="سبد خرید"
        )

        # آیکون منو + پاپ‌آپ
        menu_btn = self.build_popup_menu_button()

        right_buttons = ft.Row(
            [cart_btn, login_btn, menu_btn],
            alignment=ft.MainAxisAlignment.END,
            spacing=8,
        )

        # بخش بالایی نوار
        top_section = ft.Container(
            content=ft.Row(
                [logo, search_box, right_buttons],
                spacing=10,
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
            ),
            padding=ft.padding.only(top=10, bottom=10, left=20, right=20),
        )

        # منوی دسته‌بندی‌ها - تغییر به دکمه‌ها
        categories = [
            "دسته‌بندی کالاها",
            "سوپرمارکت",
            "پرفروش‌ترین‌ها",
            "تخفیف‌ها و پیشنهادها",
            "شگفت‌انگیزها",
            "سوالی دارید؟",
            "در نامی کالا بفروشید!",
        ]
        
        # تابع برای مدیریت کلیک روی دکمه‌های دسته‌بندی
        def on_category_click(e, category):
            if category == "در نامی کالا بفروشید!":
                self.show_product_upload_form()
            else:
                self.page.snack_bar = ft.SnackBar(
                    content=ft.Text(f"دسته‌بندی {category} انتخاب شد."),
                    open=True,
                    action="باشه",
                )
                self.page.update()
        
        # ساخت دکمه‌ها با TextButton
        category_buttons = [
            ft.TextButton(
                content=ft.Text(cat, color=ft.Colors.BLACK87, size=14),
                style=ft.ButtonStyle(
                    shape=ft.RoundedRectangleBorder(radius=8),
                    padding=ft.padding.only(left=10, right=10, top=5, bottom=5),
                ),
                on_click=lambda e, c=cat: on_category_click(e, c),
            )
            for cat in categories
        ]

        category_row = ft.Row(
            category_buttons,
            scroll="auto",
            alignment=ft.MainAxisAlignment.START,
        )

        bottom_section = ft.Container(
            content=category_row,
            padding=ft.padding.only(top=5, bottom=10, left=20, right=20),
        )

        return ft.Container(
            content=ft.Column(
                [top_section, ft.Divider(height=1, color=ft.Colors.BLACK12), bottom_section],
                spacing=0,
                tight=True,
            ),
            bgcolor=ft.Colors.WHITE,
            height=150,
            border=ft.border.only(bottom=ft.border.BorderSide(1, ft.Colors.BLACK12)),
            shadow=ft.BoxShadow(spread_radius=1, blur_radius=5, color=ft.Colors.BLACK26),
        )

    def show_product_upload_form(self):
        """نمایش فرم آپلود و ثبت محصول جدید"""
        
        # ذخیره صفحه قبلی
        previous_content = self.main_content.content
        
        # فیلدهای فرم
        product_name = ft.TextField(
            label="نام محصول", 
            hint_text="نام محصول را وارد کنید", 
            width=400,
            autofocus=True
        )
        product_specs = ft.TextField(
            label="مشخصات محصول", 
            hint_text="مشخصات محصول را وارد کنید", 
            width=400,
            multiline=True,
            min_lines=3,
            max_lines=5
        )
        product_price = ft.TextField(
            label="قیمت محصول (تومان)", 
            hint_text="مثال: 2500000", 
            width=400,
            keyboard_type=ft.KeyboardType.NUMBER
        )
        
        # انتخاب رنگ محصول
        color_options = [
            "مشکی", "سفید", "آبی", "قرمز", "سبز", "زرد", "نارنجی", "بنفش", "خاکستری"
        ]
        product_color = ft.Dropdown(
            label="رنگ محصول",
            width=400,
            options=[ft.dropdown.Option(color) for color in color_options]
        )
        
        # بخش آپلود تصویر
        image_picker = ft.FilePicker(on_result=self.on_image_picked)
        self.page.overlay.append(image_picker)
        self.page.update()
        
        # پیش‌نمایش تصویر
        self.image_preview = ft.Image(
            width=200,
            height=200,
            fit=ft.ImageFit.CONTAIN,
            border_radius=10,
            visible=False
        )
        
        upload_button = ft.ElevatedButton(
            "انتخاب تصویر محصول",
            icon=ft.Icons.UPLOAD,  # تغییر یافته - از آیکون موجود استفاده شده
            on_click=lambda _: image_picker.pick_files(
                allow_multiple=False,
                allowed_extensions=["png", "jpg", "jpeg"]
            )
        )
        
        image_upload_section = ft.Column([
            upload_button,
            self.image_preview
        ], alignment=ft.MainAxisAlignment.CENTER)
        
        # دکمه‌های انصراف و ثبت محصول
        def cancel_product_upload(_):
            self.main_content.content = previous_content
            self.page.update()
        
        def submit_product(_):
            # بررسی ورودی‌های کاربر
            if not product_name.value or not product_price.value:
                self.page.snack_bar = ft.SnackBar(
                    content=ft.Text("لطفاً نام و قیمت محصول را وارد کنید."),
                    open=True,
                )
                self.page.update()
                return
                
            # افزودن محصول جدید به لیست محصولات
            new_product = {
                "id": f"product_{random.randint(1000, 9999)}",
                "name": product_name.value,
                "specs": product_specs.value,
                "price": product_price.value,
                "color": product_color.value if product_color.value else "نامشخص",
                "image": getattr(self, "picked_image_url", "https://via.placeholder.com/200")
            }
            
            self.products.append(new_product)
            
            # نمایش محصولات در صفحه اصلی
            self.update_main_content()
            
            # پیام موفقیت
            self.page.snack_bar = ft.SnackBar(
                content=ft.Text("محصول با موفقیت ثبت شد!"),
                open=True,
            )
            self.page.update()
        
        buttons_row = ft.Row([
            ft.ElevatedButton(
                "انصراف",
                icon=ft.Icons.CANCEL,  # تغییر یافته - از آیکون موجود استفاده شده
                on_click=cancel_product_upload,
                style=ft.ButtonStyle(bgcolor=ft.colors.RED_400)
            ),
            ft.ElevatedButton(
                "ثبت محصول",
                icon=ft.Icons.CHECK_CIRCLE,  # تغییر یافته - از آیکون موجود استفاده شده
                on_click=submit_product,
                style=ft.ButtonStyle(bgcolor=ft.colors.GREEN_400)
            )
        ], alignment=ft.MainAxisAlignment.CENTER, spacing=20)
        
        # ایجاد فرم کامل
        form = ft.Column(
            [
                ft.Text("ثبت محصول جدید", size=24, weight=ft.FontWeight.BOLD),
                ft.Divider(),
                ft.Container(height=10),
                product_name,
                product_specs,
                product_price,
                product_color,
                ft.Container(height=20),
                ft.Text("تصویر محصول:", size=16),
                image_upload_section,
                ft.Container(height=30),
                buttons_row
            ],
            spacing=10,
            alignment=ft.MainAxisAlignment.START,
        )
        
        # به‌روزرسانی محتوای اصلی
        self.main_content.content = form
        self.page.update()

    def on_image_picked(self, e: ft.FilePickerResultEvent):
        """رویداد انتخاب تصویر محصول"""
        if e.files:
            self.picked_image_url = e.files[0].path
            self.image_preview.src = self.picked_image_url
            self.image_preview.visible = True
            self.page.update()

    def update_main_content(self):
        """نمایش محصولات در صفحه اصلی"""
        if not self.products:
            # اگر محصولی وجود ندارد
            self.main_content.content = ft.Column(
                [
                    ft.Text(
                        "هنوز محصولی ثبت نشده است!",
                        size=20,
                        text_align=ft.TextAlign.CENTER,
                    ),
                ],
                alignment=ft.MainAxisAlignment.CENTER,
            )
            self.page.update()
            return
            
        # ایجاد کارت‌های محصولات
        product_cards = []
        
        # تابع برای نمایش جزئیات محصول
        def show_product_details(e, product_id):
            product = next((p for p in self.products if p["id"] == product_id), None)
            if product:
                self.page.snack_bar = ft.SnackBar(
                    content=ft.Text(f"جزئیات محصول {product['name']} نمایش داده شد."),
                    open=True,
                )
                self.page.update()
        
        # ایجاد سطرهای محصولات (هر سطر حداکثر 3 محصول)
        rows = []
        current_row = []
        
        for product in self.products:
            # ساخت کارت محصول
            product_card = ft.Card(
                content=ft.Container(
                    content=ft.Column(
                        [
                            ft.Image(
                                src=product["image"],
                                width=180,
                                height=180,
                                fit=ft.ImageFit.CONTAIN,
                            ),
                            ft.Text(
                                product["name"],
                                size=16,
                                weight=ft.FontWeight.BOLD,
                                text_align=ft.TextAlign.RIGHT,
                            ),
                            ft.Text(
                                f"رنگ: {product['color']}",
                                size=14,
                                text_align=ft.TextAlign.RIGHT,
                            ),
                            ft.Text(
                                f"{product['price']} تومان",
                                size=14,
                                weight=ft.FontWeight.BOLD,
                                color=ft.colors.RED_500,
                                text_align=ft.TextAlign.RIGHT,
                            ),
                            ft.ElevatedButton(
                                "افزودن به سبد خرید",
                                icon=ft.Icons.SHOPPING_CART,  # تغییر یافته - از آیکون موجود استفاده شده
                                on_click=lambda e, p_id=product["id"]: show_product_details(e, p_id)
                            )
                        ],
                        spacing=10,
                        alignment=ft.MainAxisAlignment.START,
                    ),
                    width=200,
                    padding=10,
                )
            )
            
            current_row.append(product_card)
            
            # هر 3 محصول در یک سطر
            if len(current_row) == 3:
                rows.append(ft.Row(
                    current_row,
                    alignment=ft.MainAxisAlignment.CENTER,
                    spacing=20,
                ))
                current_row = []
        
        # اضافه کردن آخرین سطر اگر ناقص باشد
        if current_row:
            rows.append(ft.Row(
                current_row,
                alignment=ft.MainAxisAlignment.CENTER,
                spacing=20,
            ))
            
        # نمایش محصولات
        product_layout = ft.Column(
            [
                ft.Text("محصولات", size=24, weight=ft.FontWeight.BOLD),
                ft.Divider(),
                *rows
            ],
            spacing=20,
            scroll=ft.ScrollMode.AUTO,
        )
        
        self.main_content.content = product_layout
        self.page.update()

    def build_popup_menu_button(self):
        """آیکون منو با PopupMenuButton"""

        items = [
            ("wallet", "کیف پول شما", ft.Icons.ACCOUNT_BALANCE_WALLET_OUTLINED),
            ("account", "حساب کاربری شما", ft.Icons.PERSON_OUTLINE),
            ("favorites", "علاقه‌مندی‌های شما", ft.Icons.FAVORITE_BORDER),
            ("trends", "ترندترین محصولات", ft.Icons.SHOW_CHART),
            ("orders", "سفارشات شما", ft.Icons.RECEIPT_LONG_OUTLINED),
            ("support", "مراجعه به پشتیبان", ft.Icons.SUPPORT_AGENT),
            ("today_offers", "تخفیف‌های امروز", ft.Icons.LOCAL_OFFER_OUTLINED),
            ("tracking", "پیگیری مرسوله", ft.Icons.LOCAL_SHIPPING_OUTLINED),
            ("logout", "خروج / ورود", ft.Icons.LOGIN),
        ]

        def make_item(action_key: str, title: str, icon_name: str):
            return ft.PopupMenuItem(
                content=ft.Row(
                    [
                        ft.Icon(icon_name, size=18, color=ft.Colors.BLACK87),
                        ft.Text(title, size=13),
                    ],
                    tight=True,
                    spacing=10,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                ),
                on_click=lambda e, k=action_key: self.handle_menu_action(k),
            )

        menu_items = [make_item(k, t, i) for k, t, i in items]

        popup = ft.PopupMenuButton(
            items=menu_items,
            tooltip="منو",
            icon=ft.Icons.MENU,
        )
        return popup

    def handle_menu_action(self, action: str):
        actions_map = {
            "wallet": "کیف پول شما",
            "account": "حساب کاربری شما",
            "favorites": "علاقه‌مندی‌های شما",
            "trends": "ترندترین محصولات",
            "orders": "سفارشات شما",
            "support": "مراجعه به پشتیبان",
            "today_offers": "تخفیف‌های امروز",
            "tracking": "پیگیری مرسوله",
            "logout": "خروج / ورود",
        }
        title = actions_map.get(action, "منو")

        self.page.snack_bar = ft.SnackBar(
            content=ft.Text(f"{title} انتخاب شد."),
            open=True,
            action="باشه",
        )
        self.page.update()

        if action == "logout":
            self.login_button_clicked(None)

        if action == "support":
            dlg = ft.AlertDialog(
                title=ft.Text("پشتیبانی"),
                content=ft.Text(
                    "برای گفت‌وگو با پشتیبان، با شماره 021-xxxxxxx تماس بگیرید یا از بخش تیکت پیام بدهید."
                ),
                actions=[ft.TextButton("باشه", on_click=self.close_dialog)],
            )
            self.page.dialog = dlg
            dlg.open = True
            self.page.update()

    def login_button_clicked(self, e):
        first_name = ft.TextField(label="نام", hint_text="نام خود را وارد کنید", width=400)
        last_name = ft.TextField(label="نام خانوادگی", hint_text="نام خانوادگی خود را وارد کنید", width=400)
        phone_field = ft.TextField(
            label="شماره موبایل", hint_text="مثال: 09123456789", width=400, keyboard_type=ft.KeyboardType.PHONE, max_length=11
        )
        phone_error = ft.Text("شماره موبایل باید 11 رقم باشد و با 09 شروع شود", color=ft.Colors.RED, visible=False)
        accept_rules = ft.Checkbox(label="قوانین و مقررات را می‌پذیرم", value=False)
        submit_button = ft.ElevatedButton("ثبت اطلاعات", disabled=True)
        rules_text = ft.Text(
            "قوانین انضباطی: کاربر متعهد می‌شود از سرویس‌های سایت برای اهداف قانونی و مطابق با قوانین کشور استفاده کند.",
            size=12,
            color=ft.Colors.GREY,
        )

        def validate_phone(e):
            phone = phone_field.value or ""
            is_valid = bool(re.match(r"^09\d{9}$", phone))
            if phone and not is_valid:
                phone_error.visible = True
                phone_field.border_color = ft.Colors.RED
            else:
                phone_error.visible = False
                phone_field.border_color = None
            self.page.update()

        phone_field.on_change = validate_phone

        def update_submit_state(e):
            submit_button.disabled = not accept_rules.value
            self.page.update()

        accept_rules.on_change = update_submit_state

        def on_submit(e):
            if not re.match(r"^09\d{9}$", phone_field.value or ""):
                phone_error.visible = True
                phone_field.border_color = ft.Colors.RED
                self.page.update()
                return

            self.user_data["first_name"] = first_name.value or ""
            self.user_data["last_name"] = last_name.value or ""
            self.user_data["phone"] = phone_field.value or ""

            self.page.snack_bar = ft.SnackBar(
                content=ft.Text(
                    f"اطلاعات شما با موفقیت ثبت شد: {self.user_data['first_name']} {self.user_data['last_name']}"
                ),
                open=True,
            )
            self.close_dialog(None)

        submit_button.on_click = on_submit

        login_dialog = ft.AlertDialog(
            title=ft.Text("ورود به حساب کاربری"),
            content=ft.Column(
                [
                    first_name,
                    last_name,
                    phone_field,
                    phone_error,
                    ft.Container(height=10),
                    rules_text,
                    accept_rules,
                    ft.Container(height=10),
                    submit_button,
                ],
                tight=True,
                spacing=10,
            ),
            actions=[ft.TextButton("بستن", on_click=self.close_dialog)],
        )

        self.page.dialog = login_dialog
        self.page.dialog.open = True
        self.page.update()

    def close_dialog(self, e):
        if self.page.dialog:
            self.page.dialog.open = False
            self.page.update()


def main(page: ft.Page):
    DigiKalaApp(page)


if __name__ == "__main__":
    ft.app(target=main, view=ft.AppView.WEB_BROWSER)



