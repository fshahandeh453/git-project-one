import flet as ft
import re  # برای اعتبارسنجی شماره تلفن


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

        # ساخت UI
        self.build_ui()

    def build_ui(self):
        layout = ft.Column(
            [
                self.build_top_navbar(),
                ft.Container(
                    content=ft.Text(
                        "محتوای اصلی بعداً اینجا قرار خواهد گرفت",
                        size=20,
                        text_align=ft.TextAlign.CENTER,
                    ),
                    padding=ft.padding.only(top=20),
                    alignment=ft.alignment.center,
                    expand=True,
                ),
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
            icon=ft.Icons.SHOPPING_CART_OUTLINED, tooltip="سبد خرید"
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

        # منوی دسته‌بندی‌ها
        categories = [
            "دسته‌بندی کالاها",
            "سوپرمارکت",
            "پرفروش‌ترین‌ها",
            "تخفیف‌ها و پیشنهادها",
            "شگفت‌انگیزها",
            "سوالی دارید؟",
            "در دیجی‌کالا بفروشید!",
        ]
        category_buttons = [
            ft.Container(
                content=ft.Text(cat, color=ft.Colors.BLACK87),
                padding=ft.padding.only(left=10, right=10, top=5, bottom=5),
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

    def build_popup_menu_button(self):
        """آیکون منو با PopupMenuButton (بدون پارامتر position و بدون value)"""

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


