import os
import logging
from collections import defaultdict
import random
import requests
import uuid

from dotenv import load_dotenv
import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton, ReplyKeyboardMarkup, KeyboardButton, ReplyKeyboardRemove

#___________________تنظیمات ___________________
load_dotenv()
BOT_TOKEN = os.getenv("BOT_TOKEN", "8350123641:AAG5GacyNpth7WfDugg3t_GYKpGiBDCcsRA")
if not BOT_TOKEN:
    raise SystemExit("بات token تعریف نشده!")
          
# برای دیباگ کردن 
telebot.logger.setLevel(logging.INFO)
logger = telebot.logger

bot = telebot.TeleBot(BOT_TOKEN, parse_mode="HTML")

#__________________داده ها_______________________
# محصولات نمونه - 20 محصول واقعی با جزئیات کامل
PRODUCTS  =  {
    1 : {
        "name": "کتاب برنامه نویسی پایتون از مقدماتی تا پیشرفته",
        "project":"کتاب", 
        "price": 250000, 
        "desc": "آموزش کامل پایتون با مثال‌های عملی - 500 صفحه تمام رنگی",
        "shipping": 25000,
        "image": "https://images.unsplash.com/photo-1542831371-29b0f74f9713?w=400",
        "code": "BOOK001",
        "category": "کتاب"
    },
    2: {
        "name": "ماوس گیمینگ RGB حرفه‌ای", 
        "price": 1200000, 
        "desc": "دارای 6 دکمه programmable - DPI 6400 - مناسب بازی‌های حرفه‌ای",
        "shipping": 35000,
        "image": "https://images.unsplash.com/photo-1527814050087-3793815479db?w=400",
        "code": "GAD001",
        "category": "گجت"
    },
    3: {
        "name": "کیبورد مکانیکال RGB", 
        "price": 3800000, 
        "desc": "سوییچ آبی - ضد آب - طراحی ارگونومیک - نورپردازی RGB کامل",
        "shipping": 40000,
        "image": "https://images.unsplash.com/photo-1541140532154-b024d705b90a?w=400",
        "code": "GAD002",
        "category": "گجت"
    },
    4: {
        "name": "هدفون بی‌سیم نویز کنسلینگ", 
        "price": 4500000, 
        "desc": "باتری 30 ساعته - کیفیت صدای استودیویی - میکروفون حذف نویز",
        "shipping": 45000,
        "image": "https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=400",
        "code": "AUD001",
        "category": "صوتی"
    },
    5: {
        "name": "شارژر همراه 20000 میلی‌آمپر", 
        "price": 1500000, 
        "desc": "پاوربانک سریع - 3 پورت خروجی - طراحی جمع و جور",
        "shipping": 30000,
        "image": "https://images.unsplash.com/photo-1597764690524-943567a4c6e3?w=400",
        "code": "GAD003",
        "category": "گجت"
    },
    6: {
        "name": "کتاب طراحی وب با HTML و CSS", 
        "price": 180000, 
        "desc": "آموزش پروژه‌محور طراحی وب - شامل 20 پروژه عملی",
        "shipping": 25000,
        "image": "https://images.unsplash.com/photo-1544716278-ca5e3f4abd8c?w=400",
        "code": "BOOK002",
        "category": "کتاب"
    },
    7: {
        "name": "ماوس پد گیمینگ بزرگ", 
        "price": 450000, 
        "desc": "سایز 80x30cm - سطح ضد لغزش - طراحی مدرن",
        "shipping": 30000,
        "image": "https://images.unsplash.com/photo-1593640408182-31c70c8268f5?w=400",
        "code": "AD004",
        "category": "گجت"
    },
    8: {
        "name": "کتاب آموزش ماشین لرنینگ", 
        "price": 320000, 
        "desc": "از تئوری تا پیاده‌سازی - شامل کدهای نمونه پایتون",
        "shipping": 28000,
        "image": "https://images.unsplash.com/photo-1461749280684-dccba630e2f6?w=400",
        "code": "BOOK003",
        "category": "کتاب"
    },
    9: {
        "name": "اسپیکر بلوتوث قابل حمل", 
        "price": 2200000, 
        "desc": "مقاوم در برابر آب - باتری 24 ساعته - صدای استریو",
        "shipping": 35000,
        "image": "https://images.unsplash.com/photo-1608043152269-423dbba4e7e1?w=400",
        "code": "AUD002",
        "category": "صوتی"
    },
    10: {
        "name": "کیف لپ‌تپ 15 اینچی", 
        "price": 850000, 
        "desc": "ضد آب - compartments متعدد - طراحی شیک",
        "shipping": 40000,
        "image": "https://images.unsplash.com/photo-1553062407-98eeb64c6a62?w=400",
        "code": "ACC001",
        "category": "اکسسوری"
    },
    11: {
        "name": "کتاب امنیت سایبری", 
        "price": 280000, 
        "desc": "راهنمای کامل محافظت از داده‌ها و شبکه‌ها",
        "shipping": 26000,
        "image": "https://images.unsplash.com/photo-156207153-f403bf289096?w=400",
        "code": "BOOK004",
        "category": "کتاب"
    },
    12: {
        "name": "پایه لپ‌تپ آلومینیومی", 
        "price": 650000, 
        "desc": "قابل تنظیم ارتفاع - خنک‌کننده داخلی - طراحی مدرن",
        "shipping": 32000,
        "image": "https://images.unsplash.com/photo-1593642632823-8f785ba67e45?w=400",
        "code": "ACC002",
        "category": "اکسسوری"
    },
    13: {
        "name": "کتاب توسعه اپلیکیشن موبایل", 
        "price": 220000, 
        "desc": "آموزش Flutter و React Native - پروژه‌محور",
        "shipping": 25000,
        "image": "https://images.unsplash.com/photo-1516321318423-f06f85e504b3?w=400",
        "code": "BOOK005",
        "category": "کتاب"
    },
    14: {
        "name": "هارد اکسترنال 1 ترابایت", 
        "price": 2800000, 
        "desc": "USB 3.0 - انتقال داده سریع - طراحی مقاوم",
        "shipping": 35000,
        "image": "https://images.unsplash.com/photo-1583473848882-f5f9a4a2d93c?w=400",
        "code": "GAD005",
        "category": "گجت"
    },
    15: {
        "name": "کابل شارژر سریع Type-C", 
        "price": 280000, 
        "desc": "طول 2 متر - پشتیبانی از شارژ سریع - بافت نایلونی",
        "shipping": 20000,
        "image": "https://images.unsplash.com/photo-1583394838336-acd977736f90?w=400",
        "code": "ACC003",
        "category": "اکسسوری"
    },
    16: {
        "name": "کتاب هوش مصنوعی پیشرفته", 
        "price": 350000, 
        "desc": "مباحث پیشرفته AI - شبکه‌های عصبی - Deep Learning",
        "shipping": 28000,
        "image": "https://images.unsplash.com/photo-1573164713714-d95e436ab8d6?w=400",
        "code": "BOOK006",
        "category": "کتاب"
    },
    17: {
        "name": "وبکم HD 1080p", 
        "price": 1800000, 
        "desc": "میکروفون داخلی - پایه قابل تنظیم - مناسب کنفرانس",
        "shipping": 30000,
        "image": "https://images.unsplash.com/photo-1565598621680-94c48b04e56f?w=400",
        "code": "GAD006",
        "category": "گجت"
    },
    18: {
        "name": "کتاب پایگاه داده و SQL", 
        "price": 190000, 
        "desc": "آموزش کامل طراحی دیتابیس و کوئری نویسی",
        "shipping": 25000,
        "image": "https://images.unsplash.com/photo-1481627834876-b7833e8f5570?w=400",
        "code": "BOOK007",
        "category": "کتاب"
    },
    19: {
        "name": "لامپ هوشمند RGB", 
        "price": 1200000, 
        "desc": "کنترل با موبایل - 16 میلیون رنگ - تنظیم روشنایی",
        "shipping": 30000,
        "image": "https://images.unsplash.com/photo-1507473885765-e6ed057f782c?w=400",
        "code": "GAD007",
        "category": "گجت"
    },
    20: {
        "name": "کتاب الگوریتم و داده‌ساختار", 
        "price": 300000, 
        "desc": "آموزش ساختار داده‌ها و الگوریتم‌های پیشرفته",
        "shipping": 27000,
        "image": "https://images.unsplash.com/photo-1532012197267-da84d127e765?w=400",
        "code": "BOOK008",
        "category": "کتاب"
    }
}

# سبد خرید کاربران: user_id => {product_id: qty}
CARTS = defaultdict(lambda: defaultdict(int))

# علاقه‌مندی‌های کاربران: user_id => set(product_id)
FAVORITES = defaultdict(set)

# وضعیت های ثبت سفارش : user_id => {"step" : "name"/"phone"/"address","order": {...}}
ORDER_FLOW = {}
PROFILE_FLOW = {}

# پروفایل کاربران
USER_PROFILES = defaultdict(dict)

# وضعیت کاربران برای ذخیره اطلاعات مختلف
USER_STATES = defaultdict(dict)

# داده‌های سرگرمی‌ها
user_data = {}
awaiting_name = set()
awaiting_memory = set()

# تاریخچه سفارشات
ORDER_HISTORY = defaultdict(list)

#___________________توابع کمکی_______________________
def money(n: int) -> str:
    return f"{n:,} تومان"

def build_profile_summary(profile: dict) -> str:
    """ساخت خلاصه پروفایل"""
    return (
        "✅ پروفایل شما تکمیل شد!\n\n"
        f"🧑🏻 نام: {profile.get('fullname', 'ثبت نشده')}\n"
        f"📱 شماره: {profile.get('phone', 'ثبت نشده')}\n"
        f"📍 آدرس: {profile.get('address', 'ثبت نشده')}\n"
        f"📮 کد پستی: {profile.get('postalcode', 'ثبت نشده')}\n"
        f"📧 ایمیل: {profile.get('email', 'ثبت نشده')}\n\n"
        "می‌توانید اطلاعات را ویرایش کنید یا به خرید ادامه دهید."
    )

def complete_single_field_edit(message, state, user_id):
    """پس از ویرایش یک فیلد خاص، به منوی ویرایش بازگردید"""
    profile = state["profile"]
    field_to_edit = state.get("field_to_edit", "")
    
    # پیام تأیید برای فیلد ویرایش شده
    field_names = {
        "fullname": "نام",
        "phone": "شماره تماس", 
        "address": "آدرس",
        "postalcode": "کد پستی",
        "email": "ایمیل"
    }
    
    bot.reply_to(message, f"✅ {field_names.get(field_to_edit, field_to_edit)} با موفقیت ویرایش شد!")
    
    # نمایش پروفایل کامل و بازگشت به منوی ویرایش
    bot.send_message(message.chat.id, build_profile_summary(profile), 
                   reply_markup=profile_completion_keyboard())
    
    # ذخیره پروفایل کاربر
    USER_PROFILES[user_id] = profile
    
    # حذف کاربر از جریان پروفایل (اما اطلاعات پروفایل رو نگه دار)
    if user_id in PROFILE_FLOW:
        # فقط اطلاعات پروفایل رو نگه دار و بقیه state رو پاک کن
        profile_data = PROFILE_FLOW[user_id]["profile"]
        PROFILE_FLOW[user_id] = {"profile": profile_data}

def send_product_details(chat_id, product_id, message_id=None):
    """ارسال اطلاعات کامل محصول با عکس"""
    product = PRODUCTS.get(product_id)
    if not product:
        return
    
    # محاسبه قیمت نهایی برای یک محصول
    final_price = product["price"] + product["shipping"]
    
    # ساخت متن کامل محصول
    product_text = (
        f"<b>{product['name']}</b>\n\n"
        f"📦 <b>کد محصول:</b> {product['code']}\n"
        f"🏷️ <b>قیمت محصول:</b> {money(product['price'])}\n"
        f"🚚 <b>هزینه ارسال:</b> {money(product['shipping'])}\n"
        f"💰 <b>قیمت نهایی (۱ عدد):</b> {money(final_price)}\n\n"
        f"📝 <b>توضیحات:</b>\n{product['desc']}\n\n"
        f"📂 <b>دسته‌بندی:</b> {product['category']}\n\n"
        f"👉 برای محاسبه قیمت نهایی با تعداد بیشتر، محصول را به سبد خرید اضافه کنید."
    )
    
    keyboard = product_keyboard(product_id)
    
    if message_id:
        # ویرایش پیام موجود
        try:
            bot.edit_message_media(
                chat_id=chat_id,
                message_id=message_id,
                media=telebot.types.InputMediaPhoto(
                    media=product["image"],
                    caption=product_text,
                    parse_mode="HTML"
                ),
                reply_markup=keyboard
            )
        except Exception as e:
            logger.error(f"Error editing message: {e}")
            try:
                bot.edit_message_caption(
                    chat_id=chat_id,
                    message_id=message_id,
                    caption=product_text,
                    reply_markup=keyboard,
                    parse_mode="HTML"
                )
            except Exception as e2:
                logger.error(f"Error editing caption: {e2}")
    else:
        # ارسال پیام جدید
        try:
            bot.send_photo(
                chat_id=chat_id,
                photo=product["image"],
                caption=product_text,
                reply_markup=keyboard,
                parse_mode="HTML"
            )
        except Exception as e:
            # اگر ارسال عکس با مشکل مواجه شد، فقط متن ارسال شود
            logger.error(f"Error sending photo: {e}")
            bot.send_message(
                chat_id=chat_id,
                text=product_text,
                reply_markup=keyboard,
                parse_mode="HTML"
            )

def catalog_paginated_keyboard(page: int = 0) -> InlineKeyboardMarkup:
    """کیبورد کاتالوگ با صفحه‌بندی"""
    items_per_page = 10
    start_idx = page * items_per_page
    end_idx = min(start_idx + items_per_page, len(PRODUCTS))
    
    keyboard = InlineKeyboardMarkup(row_width=1)
    
    # اضافه کردن محصولات صفحه فعلی
    for pid in range(start_idx + 1, end_idx + 1):
        product = PRODUCTS.get(pid)
        if product:
            keyboard.add(InlineKeyboardButton(
                f"{product['name']} - {money(product['price'])}", 
                callback_data=f"prod:{pid}"
            ))
    
    # دکمه‌های صفحه‌بندی
    total_pages = (len(PRODUCTS) + items_per_page - 1) // items_per_page
    page_buttons = []
    
    if total_pages > 1:
        if page > 0:
            page_buttons.append(InlineKeyboardButton("◀️ صفحه قبلی", callback_data=f"nav:catalog:prev:{page}"))
        
        page_buttons.append(InlineKeyboardButton(f"{page + 1}/{total_pages}", callback_data="noop"))
        
        if page < total_pages - 1:
            page_buttons.append(InlineKeyboardButton("صفحه بعدی ▶️", callback_data=f"nav:catalog:next:{page}"))
    
    if page_buttons:
        keyboard.row(*page_buttons)
    
    # دکمه‌های پایین
    keyboard.row(
        InlineKeyboardButton("🛒 سبد خرید", callback_data="cart:view"),
        InlineKeyboardButton("❤️ علاقه‌مندی‌ها", callback_data="favorites:view")
    )
    keyboard.row(
        InlineKeyboardButton("🏠 منوی اصلی", callback_data="main_menu"),
        InlineKeyboardButton("📞 پشتیبانی", callback_data="support")
    )
    
    return keyboard

def product_keyboard(pid: int) -> InlineKeyboardMarkup:
    mkproduct = InlineKeyboardMarkup(row_width=2)
    
    # دکمه‌های اصلی - در یک ردیف
    mkproduct.row(
        InlineKeyboardButton("افزودن به سبد خرید➕", callback_data=f"cart:add:{pid}"),
        InlineKeyboardButton("❤️ افزودن به علاقه‌مندی", callback_data=f"favorites:add:{pid}")
    )
    
    # دکمه‌های پیمایش محصولات
    prev_pid = pid - 1 if pid > 1 else len(PRODUCTS)
    next_pid = pid + 1 if pid < len(PRODUCTS) else 1
    
    mkproduct.row(
        InlineKeyboardButton("◀ محصول قبلی", callback_data=f"nav:prev:{pid}"),
        InlineKeyboardButton("محصول بعدی ▶", callback_data=f"nav:next:{pid}")
    )
    mkproduct.row(
        InlineKeyboardButton("📋 لیست محصولات", callback_data="catalog"),
        InlineKeyboardButton("🛒 سبد خرید", callback_data="cart:view")
    )
    
    # دکمه‌های کمکی
    mkproduct.row(
        InlineKeyboardButton("🏠 منوی اصلی", callback_data="main_menu"),
        InlineKeyboardButton("📞 پشتیبانی", callback_data="support")
    )
    
    return mkproduct

def favorites_keyboard() -> InlineKeyboardMarkup:
    """کیبورد علاقه‌مندی‌ها"""
    mkfav = InlineKeyboardMarkup(row_width=1)
    mkfav.add(InlineKeyboardButton("🔙 بازگشت به منوی اصلی", callback_data="main_menu"))
    return mkfav

def build_favorites_text(user_id: int) -> str:
    """ساخت متن علاقه‌مندی‌های کاربر"""
    favorites = FAVORITES.get(user_id, set())
    if not favorites:
        return "❤️ لیست علاقه‌مندی‌های شما خالی است."
    
    lines = ["❤️ <b>لیست علاقه‌مندی‌های شما:</b>\n" + "─" * 30]
    
    for pid in sorted(favorites):
        product = PRODUCTS.get(pid)
        if product:
            final_price = product["price"] + product["shipping"]
            lines.append(
                f"📦 {product['name']}\n"
                f"   قیمت: {money(final_price)}\n"
                f"   کد: {product['code']}\n"
                f"   [مشاهده محصول](callback:prod:{pid})"
            )
    
    lines.append("─" * 30)
    lines.append(f"📊 تعداد کل: {len(favorites)} محصول")
    
    return "\n".join(lines)

def build_cart_text(user_id: int) -> tuple[str, int]:
    items = CARTS[user_id]
    if not items:
        return "سبد خرید شما خالی است ", 0
    
    lines = ["🛒 <b>سبد خرید شما:</b>\n" + "─" * 30]
    total_products = 0
    total_shipping = 0
    
    for pid, qty in items.items():
        product = PRODUCTS.get(pid)
        if not product:
            continue
            
        subtotal = product["price"] * qty
        product_shipping = product["shipping"] * qty
        total_products += subtotal
        total_shipping += product_shipping
        
        lines.append(
            f"📦 {product['name']}\n"
            f"   تعداد: {qty} × {money(product['price'])} = {money(subtotal)}\n"
            f"   ارسال: {money(product_shipping)}"
        )
    
    final_total = total_products + total_shipping
    
    lines.extend([
        "─" * 30,
        f"📊 جمع محصولات: {money(total_products)}",
        f"🚚 جمع هزینه ارسال: {money(total_shipping)}",
        f"💰 <b>مبلغ قابل پرداخت: {money(final_total)}</b>",
        f"\n📦 تعداد کل آیتم‌ها: {sum(items.values())} عدد"
    ])
    
    return "\n".join(lines), final_total

def cart_keyboard() -> InlineKeyboardMarkup:
    mkcart = InlineKeyboardMarkup(row_width=2)
    mkcart.add(
        InlineKeyboardButton("ثبت سفارش✅", callback_data="checkout"),
        InlineKeyboardButton("خالی کردن سبد خرید🗑", callback_data="cart:clear")
    )
    mkcart.add(InlineKeyboardButton("ادامه خرید🛒", callback_data="catalog"))
    return mkcart

def start_keyboard() -> InlineKeyboardMarkup:
    """کیبورد منوی اصلی"""
    mkstart = InlineKeyboardMarkup(row_width=1)
    mkstart.add(InlineKeyboardButton("پروفایل کاربری🧑🏻", callback_data="profile:start"))
    mkstart.add(InlineKeyboardButton("لیست محصولات🛒", callback_data="catalog"))
    mkstart.add(InlineKeyboardButton("سبد خرید🛍️", callback_data="cart:view"))
    mkstart.add(InlineKeyboardButton("❤️ علاقه‌مندی‌ها", callback_data="favorites:view"))
    mkstart.add(InlineKeyboardButton("📋 تاریخچه سفارشات", callback_data="order_history"))
    mkstart.add(InlineKeyboardButton("🎮 سرگرمی‌ها", callback_data="entertainment"))
    mkstart.add(InlineKeyboardButton("🎫 درباره ما", callback_data="about_us"))
    mkstart.add(InlineKeyboardButton("📖 راهنما", callback_data="help:view"))
    return mkstart

def profile_step_keyboard(step: str) -> InlineKeyboardMarkup:
    mkpro = InlineKeyboardMarkup(row_width=1)
    if step == "phone":
        mkpro.add(InlineKeyboardButton("برگشت به نام⬅", callback_data="profile:back:fullname"))
    elif step == "address":
        mkpro.add(InlineKeyboardButton("برگشت به شماره⬅", callback_data="profile:back:phone"))    
    elif step == "postalcode":
        mkpro.add(InlineKeyboardButton("برگشت به آدرس⬅", callback_data="profile:back:address"))
    elif step == "email":
        mkpro.add(InlineKeyboardButton("برگشت به کد پستی⬅", callback_data="profile:back:postalcode"))
    return mkpro

def profile_step_keyboard_with_skip(step: str) -> InlineKeyboardMarkup:
    """کیبورد مراحل پروفایل با دکمه رد کردن"""
    mkpro = InlineKeyboardMarkup(row_width=2)
    
    if step == "phone":
        mkpro.add(
            InlineKeyboardButton("برگشت به نام⬅", callback_data="profile:back:fullname"),
            InlineKeyboardButton("رد کردن این مرحله⏭", callback_data=f"profile:skip:{step}")
        )
    elif step == "address":
        mkpro.add(
            InlineKeyboardButton("برگشت به شماره⬅", callback_data="profile:back:phone"),
            InlineKeyboardButton("رد کردن این مرحله⏭", callback_data=f"profile:skip:{step}")
        )
    elif step == "postalcode":
        mkpro.add(
            InlineKeyboardButton("برگشت به آدرس⬅", callback_data="profile:back:address"),
            InlineKeyboardButton("رد کردن این مرحله⏭", callback_data=f"profile:skip:{step}")
        )
    elif step == "email":
        mkpro.add(
            InlineKeyboardButton("برگشت به کد پستی⬅", callback_data="profile:back:postalcode"),
            InlineKeyboardButton("رد کردن این مرحله⏭", callback_data=f"profile:skip:{step}")
        )
    return mkpro

def profile_edit_keyboard() -> InlineKeyboardMarkup:
    """کیبورد ویرایش پروفایل"""
    mkedit = InlineKeyboardMarkup(row_width=2)
    mkedit.add(
        InlineKeyboardButton("ویرایش نام✏️", callback_data="profile:edit:fullname"),
        InlineKeyboardButton("ویرایش شماره📱", callback_data="profile:edit:phone")
    )
    mkedit.add(
        InlineKeyboardButton("ویرایش آدرس📍", callback_data="profile:edit:address"),
        InlineKeyboardButton("ویرایش کد پستی📮", callback_data="profile:edit:postalcode")
    )
    mkedit.add(
        InlineKeyboardButton("ویرایش ایمیل📧", callback_data="profile:edit:email"),
        InlineKeyboardButton("بازگشت به منوی اصلی🏠", callback_data="main_menu")
    )
    return mkedit

def profile_completion_keyboard() -> InlineKeyboardMarkup:
    """کیبورد پس از تکمیل پروفایل"""
    mkcomplete = InlineKeyboardMarkup(row_width=1)
    mkcomplete.add(InlineKeyboardButton("ویرایش پروفایل✏️", callback_data="profile:edit"))
    mkcomplete.add(InlineKeyboardButton("منوی اصلی🏠", callback_data="main_menu"))
    return mkcomplete

def help_keyboard() -> InlineKeyboardMarkup:
    """کیبورد راهنما"""
    mkhelp = InlineKeyboardMarkup(row_width=1)
    mkhelp.add(InlineKeyboardButton("🔙 بازگشت به منوی اصلی", callback_data="main_menu"))
    return mkhelp

def catalog_keyboard_with_floating() -> InlineKeyboardMarkup:
    """کیبورد کاتالوگ با منوی شناور"""
    combined = InlineKeyboardMarkup(row_width=1)
    
    # اضافه کردن محصولات
    for pid, p in PRODUCTS.items():
        combined.add(InlineKeyboardButton(f"{p['name']} - {money(p['price'])}", callback_data=f"prod:{pid}"))
    
    # اضافه کردن منوی شناور
    combined.row(
        InlineKeyboardButton("◀️", callback_data="nav:catalog:prev:0"),
        InlineKeyboardButton("🛒 سبد خرید", callback_data="cart:view"),
        InlineKeyboardButton("❤️", callback_data="favorites:view"),
        InlineKeyboardButton("▶️", callback_data="nav:catalog:next:0")
    )
    combined.row(
        InlineKeyboardButton("🏠 منوی اصلی", callback_data="main_menu"),
        InlineKeyboardButton("📞 پشتیبانی", callback_data="support")
    )
    
    return combined

def cart_keyboard_with_floating() -> InlineKeyboardMarkup:
    """کیبورد سبد خرید با منوی شناور"""
    combined = InlineKeyboardMarkup(row_width=2)
    
    # دکمه‌های اصلی سبد خرید
    combined.add(
        InlineKeyboardButton("ثبت سفارش✅", callback_data="checkout"),
        InlineKeyboardButton("خالی کردن سبد خرید🗑", callback_data="cart:clear")
    )
    combined.add(InlineKeyboardButton("ادامه خرید🛒", callback_data="catalog"))
    
    # منوی شناور
    combined.row(
        InlineKeyboardButton("🏠 منوی اصلی", callback_data="main_menu"),
        InlineKeyboardButton("📦 محصولات", callback_data="catalog")
    )
    combined.add(InlineKeyboardButton("📞 پشتیبانی", callback_data="support"))
    
    return combined

# منوی شناور پایین صفحه (Reply Keyboard)
def main_reply_keyboard():
    """منوی شناور اصلی"""
    keyboard = ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    keyboard.add(
        KeyboardButton("🧑🏻 پروفایل"),
        KeyboardButton("📦 محصولات"),
        KeyboardButton("🛒 سبد خرید"),
        KeyboardButton("🏠 منوی اصلی")
    )
    keyboard.add(
        KeyboardButton("📋 تاریخچه سفارشات"),
        KeyboardButton("🎮 سرگرمی"),
        KeyboardButton("🎫 درباره ما"),
        KeyboardButton("📞 پشتیبانی")
    )
    keyboard.add(KeyboardButton("❤️ علاقه‌مندی‌ها"))
    keyboard.add(KeyboardButton("📖 راهنما"))
    return keyboard

def remove_reply_keyboard():
    """حذف منوی شناور"""
    return ReplyKeyboardRemove(selective=False)

def profile_reply_keyboard():
    """منوی شناور برای بخش پروفایل"""
    keyboard = ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    keyboard.add(
        KeyboardButton("🔙 بازگشت"),
        KeyboardButton("🏠 منوی اصلی")
    )
    return keyboard

def catalog_reply_keyboard():
    """منوی شناور برای بخش محصولات"""
    keyboard = ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    keyboard.add(
        KeyboardButton("🛒 سبد خرید"),
        KeyboardButton("🧑🏻 پروفایل"),
        KeyboardButton("🏠 منوی اصلی"),
        KeyboardButton("📞 پشتیبانی")
    )
    keyboard.add(KeyboardButton("❤️ علاقه‌مندی‌ها"))
    keyboard.add(KeyboardButton("📖 راهنما"))
    return keyboard

def cart_reply_keyboard():
    """منوی شناور برای بخش سبد خرید"""
    keyboard = ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    keyboard.add(
        KeyboardButton("📦 ادامه خرید"),
        KeyboardButton("🧑🏻 پروفایل"),
        KeyboardButton("🏠 منوی اصلی"),
        KeyboardButton("📞 پشتیبانی")
    )
    keyboard.add(KeyboardButton("❤️ علاقه‌مندی‌ها"))
    keyboard.add(KeyboardButton("📖 راهنما"))
    return keyboard

# ------------------- توابع مربوط به سرگرمی‌ها -------------------
def entertainment_keyboard() -> InlineKeyboardMarkup:
    """کیبورد سرگرمی‌ها"""
    mkentertainment = InlineKeyboardMarkup(row_width=2)
    mkentertainment.add(
        InlineKeyboardButton("🎮 سنگ‌کاغذ‌قیچی", callback_data="rps"),
        InlineKeyboardButton("🔢 حدس عدد", callback_data="guess"),
        InlineKeyboardButton("📜 تاریخچه بازی‌ها", callback_data="history"),
        InlineKeyboardButton("❓ راهنمایی", callback_data="guide")
    )
    mkentertainment.add(InlineKeyboardButton("🔙 بازگشت به منوی اصلی", callback_data="main_menu"))
    return mkentertainment

def about_us_keyboard() -> InlineKeyboardMarkup:
    """کیبورد درباره ما"""
    mkabout = InlineKeyboardMarkup(row_width=1)
    mkabout.add(InlineKeyboardButton("🔙 بازگشت به منوی اصلی", callback_data="main_menu"))
    return mkabout

def build_about_us_text() -> str:
    """ساخت متن درباره ما"""
    return (
        "🎫 <b>درباره ما</b>\n\n"
        "فاطمه شاهنده: ساخت بخشی از قسمت سرگرمی ها و قرار دادن محصولات\n"
        "ناعمه زارع: توسعه بخش پروفایل کاربری\n" 
        "سارینا زاهدی: توسعه بخش سبد خرید و پنل کاربری فروشنده\n\n"
        "فاطمه رضایی: توسعه بخش محصولات و کاتالوگ\n\n"
        "ما یک تیم متعهد و پرانرژی هستیم که با هدف ارائه بهترین خدمات به شما عزیزان گرد هم آمده‌ایم. "
        "کیفیت و رضایت شما برای ما در اولویت است."
    )

def build_entertainment_text() -> str:
    """ساخت متن سرگرمی‌ها"""
    return (
        "🎮 <b>سرگرمی‌ها</b>\n\n"
        "به بخش سرگرمی خوش آمدید! اینجا می‌توانید از بازی‌های جذاب لذت ببرید و امتیاز کسب کنید.\n\n"
        "🎮 سنگ‌کاغذ‌قیچی: بازی کلاسیک در 3 دور\n"
        "🔢 حدس عدد: عدد بین 1-100 را در 5 تلاش حدس بزن\n"
        "📜 تاریخچه بازی: نتایج بازی‌های گذشته\n\n"
        "یک بازی انتخاب کنید و شروع کنید!"
    )

def send_rps_options(chat_id, round_num):
    """ارسال گزینه‌های سنگ کاغذ قیچی"""
    markup = InlineKeyboardMarkup(row_width=3)
    markup.add(
        InlineKeyboardButton("🪨 سنگ", callback_data="rock"),
        InlineKeyboardButton("📄 کاغذ", callback_data="paper"),
        InlineKeyboardButton("✂️ قیچی", callback_data="scissors")
    )
    markup.add(InlineKeyboardButton("🔙 بازگشت به سرگرمی", callback_data="entertainment"))
    
    bot.send_message(chat_id, f"🎮 دور {round_num} از ۳ - انتخاب کن:", reply_markup=markup)

def get_rps_result(user_choice, bot_choice):
    """نتیجه بازی سنگ کاغذ قیچی"""
    if user_choice == bot_choice:
        return "مساوی!"
    wins = {'rock': 'scissors', 'scissors': 'paper', 'paper': 'rock'}
    return "بردی!" if wins[user_choice] == bot_choice else "باختی!"

def handle_rps_turn(user_id, user_choice):
    """مدیریت نوبت بازی سنگ کاغذ قیچی"""
    chat_id = user_id
    bot_choice = random.choice(["rock", "paper", "scissors"])
    result = get_rps_result(user_choice, bot_choice)

    user_data[user_id]['rps_round'] += 1
    round_num = user_data[user_id]['rps_round']

    if result == "بردی!":
        user_data[user_id]['rps_user_score'] += 1
    elif result == "باختی!":
        user_data[user_id]['rps_bot_score'] += 1

    # ثبت تاریخچه هر دور
    user_data[user_id]['history'].append(
        f"سنگ‌کاغذ‌قیچی دور {round_num}: {user_choice} vs {bot_choice} → {result}"
    )

    # ایجاد کیبورد برای دور بعدی یا پایان بازی
    markup = InlineKeyboardMarkup()
    if round_num < 3:
        markup.add(InlineKeyboardButton("🎮 دور بعدی", callback_data="rps"))
    markup.add(InlineKeyboardButton("🔙 بازگشت به سرگرمی", callback_data="entertainment"))

    bot.send_message(
        chat_id,
        f"🎮 دور {round_num} از ۳\n"
        f"👤 تو: {user_choice}\n"
        f"🤖 ربات: {bot_choice}\n"
        f"📊 نتیجه: {result}\n"
        f"⭐ امتیاز تو: {user_data[user_id]['rps_user_score']} | امتیاز ربات: {user_data[user_id]['rps_bot_score']}",
        reply_markup=markup
    )

    if round_num >= 3:
        final_user = user_data[user_id]['rps_user_score']
        final_bot = user_data[user_id]['rps_bot_score']
        
        if final_user == final_bot:
            result_text = "⚖️ مساوی شد!"
        elif final_user > final_bot:
            result_text = "🎉 بردی!"
            # ثبت امتیاز
            user_data[user_id]['score']['rps'] += final_user
        else:
            result_text = "❌ باختی!"

        # تاریخچه نتیجه نهایی
        user_data[user_id]['history'].append(
            f"نتیجه نهایی سنگ‌کاغذ‌قیچی: تو {final_user} - ربات {final_bot} → {result_text}"
        )

        # کیبورد نهایی
        final_markup = InlineKeyboardMarkup()
        final_markup.add(InlineKeyboardButton("🔙 بازگشت به سرگرمی", callback_data="entertainment"))

        bot.send_message(
            chat_id,
            f"🎮 بازی تمام شد!\n"
            f"🏆 نتیجه نازی: {result_text}\n"
            f"📊 امتیاز نهایی → تو: {final_user} | ربات: {final_bot}\n"
            f"⭐ امتیاز کلی تو: {user_data[chat_id]['score']['rps']}",
            reply_markup=final_markup
        )

def start_guess_game(user_id):
    """شروع بازی حدس عدد"""
    if user_id not in user_data:
        user_data[user_id] = {
            'name': 'بازیکن',
            'score': {'rps': 0, 'guess': 0},
            'history': [],
            'memories': [],
            'rps_round': 0,
            'rps_user_score': 0,
            'rps_bot_score': 0,
            'guess_attempts': 0
        }
    
    # تولید عدد تصادفی بین 1 تا 100
    user_data[user_id]['target'] = random.randint(1, 100)
    user_data[user_id]['guess_attempts'] = 0
    
    # ایجاد کیبورد با دکمه بازگشت
    markup = InlineKeyboardMarkup()
    markup.add(InlineKeyboardButton("🔙 بازگشت به سرگرمی", callback_data="entertainment"))
    
    return markup

def handle_guess_turn(user_id, guess_number):
    """پردازش حدس کاربر و برگرداندن نتیجه"""
    if user_id not in user_data or 'target' not in user_data[user_id]:
        return None, None
    
    target = user_data[user_id]['target']
    user_data[user_id]['guess_attempts'] += 1
    attempts = user_data[user_id]['guess_attempts']
    attempts_left = 5 - attempts
    
    # بررسی نتیجه حدس
    if guess_number == target:
        # کاربر برنده شده
        score_earned = 6 - attempts  # امتیاز بر اساس تعداد تلاش‌ها
        user_data[user_id]['score']['guess'] += score_earned
        
        # ثبت در تاریخچه
        user_data[user_id]['history'].append(
            f"حدس عدد: عدد {target} در {attempts} تلاش حدس زده شد ✅"
        )
        
        # حذف بازی جاری
        del user_data[user_id]['target']
        
        return "win", f"🎉 آفرین! درست حدس زدی!\n📊 تعداد تلاش: {attempts}\n🏆 امتیاز کسب شده: {score_earned}"
    
    elif attempts >= 5:
        # کاربر بازنده شده
        user_data[user_id]['history'].append(
            f"حدس عدد: شکست در حدس عدد {target} بعد از ۵ تلاش"
        )
        
        # حذف بازی جاری
        del user_data[user_id]['target']
        
        return "lose", f"❌ باختی! عدد درست: {target}\n📊 تعداد تلاش: 5/5"
    
    else:
        # راهنمایی برای حدس بعدی
        if guess_number < target:
            hint = "⬆️ عدد بزرگ‌تری حدس بزن!"
        else:
            hint = "⬇️ عدد کوچک‌تری حدس بزن!"
        
        return "continue", f"{hint}\n📊 تلاش‌های باقیمانده: {attempts_left}"

def send_user_profile(chat_id):
    """ارسال پروفایل کاربر"""
    user = bot.get_chat(chat_id)
    tg_name = f"{user.first_name or ''} {user.last_name or ''}".strip() or "—"
    username = f"@{user.username}" if getattr(user, "username", None) else "—"

    # اگر کاربر نامی در ابتدای ربات وارد کرده باشد:
    display_name = user_data.get(chat_id, {}).get('name', tg_name)

    score_rps = user_data.get(chat_id, {}).get('score', {}).get('rps', 0)
    score_guess = user_data.get(chat_id, {}).get('score', {}).get('guess', 0)

    caption = (
        f"👤 <b>پروفایل شما</b>\n"
        f"نام نمایشی: <b>{display_name}</b>\n"
        f"نام تلگرام: {tg_name}\n"
        f"نام کاربری: {username}\n"
        f"امتیاز سنگ‌کاغذ‌قیچی: <b>{score_rps}</b>\n"
        f"امتیاز حدس عدد: <b>{score_guess}</b>"
    )

    try:
        photos = bot.get_user_profile_photos(chat_id, limit=1)
        if photos.total_count > 0:
            file_id = photos.photos[0][0].file_id
            file_info = bot.get_file(file_id)
            url = f"https://api.telegram.org/file/bot{BOT_TOKEN}/{file_info.file_path}"
            photo_bytes = requests.get(url, timeout=10).content
            bot.send_photo(chat_id, photo=photo_bytes, caption=caption)
        else:
            bot.send_message(chat_id, caption)
    except Exception:
        bot.send_message(chat_id, caption)

def send_main_menu(chat_id):
    """ارسال منوی اصلی"""
    main_menu_text = (
        "🏠 منوی اصلی\n\n"
        "لطفاً یکی از گزینه‌های زیر را انتخاب کنید:"
    )
    
    mkmain = InlineKeyboardMarkup(row_width=1)
    mkmain.add(InlineKeyboardButton("پروفایل کاربری🧑🏻", callback_data="profile:edit"))
    mkmain.add(InlineKeyboardButton("لیست محصولات🛒", callback_data="catalog"))
    mkmain.add(InlineKeyboardButton("سبد خرید🛍️", callback_data="cart:view"))
    mkmain.add(InlineKeyboardButton("❤️ علاقه‌مندی‌ها", callback_data="favorites:view"))
    mkmain.add(InlineKeyboardButton("📋 تاریخچه سفارشات", callback_data="order_history"))
    mkmain.add(InlineKeyboardButton("🎮 سرگرمی‌ها", callback_data="entertainment"))
    mkmain.add(InlineKeyboardButton("🎫 درباره ما", callback_data="about_us"))
    mkmain.add(InlineKeyboardButton("📖 راهنما", callback_data="help:view"))
    mkmain.add(InlineKeyboardButton("📞 پشتیبانی", callback_data="support"))
    
    bot.send_message(chat_id, main_menu_text, reply_markup=mkmain)

def build_help_text() -> str:
    """ساخت متن راهنما"""
    return (
        "📖 <b>راهنمای استفاده از فروشگاه</b>\n\n"
        "به فروشگاه ما خوش آمدید!\n\n"
        
        "👩🏻👦🏻 <b>پروفایل کاربری:</b>\n"
        "لطفا ابتدا پروفایل کاربری خود را تکمیل کنید تا برای استفاده از ربات به مشکل نخورید. "
        "برای ساخت پروفایل کاربری در منوی اصلی گزینه پروفایل کاربری را انتخاب میکنیم سپس "
        "نام و نام خانوادگی، شماره همراه، کد پستی، آدرس، ایمیل را وارد کنید.\n\n"
        
        "📄 <b>لیست محصولات:</b>\n"
        "با زدن دکمه لیست محصولات برای شما یک صفحه با ده محصول باز میشود که با زدن دکمه صفحه بعد "
        "میتوانید به صفحه بعد بروید. اگر روی محصولی در لیست کلیک کنید عکس محصول و مشخصات آن "
        "محصول برای شما نمایش داده میشود. در زیر محصولات دکمه‌هایی از جمله دکمه سبد خرید، "
        "افزودن علاقه‌مندی‌ها, افزودن به سبد خرید, برگشت به لیست محصولات, برگشت به منوی اصلی, "
        "پشتیبانی و دکمه‌هایی برای رفتن به محصول بعدی و قبلی وجود دارد.\n\n"
        
        "🛒 <b>سبد خرید:</b>\n"
        "در زیر محصولات دکمه سبد خرید قرار دارد. با زدن این دکمه هر محصولی که انتخاب کردید "
        "به سبد خرید می‌رود و قیمت نهایی (جمع قیمت تمام محصولات انتخاب شده توسط شما و هزینه پست) "
        "نمایش داده می‌شود و می‌توان محصول را سفارش داد.\n\n"
        
        "❤ <b>علاقه‌مندی‌ها:</b>\n"
        "قسمت علاقه‌مندی‌ها برای انتخاب و مقایسه محصولات دلخواه هست. با زدن دکمه افزودن به "
        "علاقه‌مندی‌ها به لیست علاقه‌مندی‌ها اضافه می‌شود. از طریق منوی اصلی با زدن دکمه "
        "علاقه‌مندی‌ها می‌توانید به محصولاتی که انتخاب کردید دسترسی داشته باشید.\n\n"
        
        "🎮 <b>سرگرمی‌ها:</b>\n"
        "بخش سرگرمی شامل بازی‌های جذابی مانند سنگ کاغذ قیچی و حدس عدد است که می‌توانید "
        "از آنها لذت ببرید و امتیاز کسب کنید.\n\n"
        
        "👩🏻‍💼 <b>پشتیبانی:</b>\n"
        "در پشتیبانی راه‌های ارتباط با ما قرار گرفته. در صورت بروز مشکل لطفا به нам خبر دهید."
    )

def order_confirmation_keyboard() -> InlineKeyboardMarkup:
    """کیبورد تأیید اطلاعات سفارش"""
    keyboard = InlineKeyboardMarkup(row_width=2)
    keyboard.add(
        InlineKeyboardButton("✅ بله، صحیح است", callback_data="order:confirm"),
        InlineKeyboardButton("✏️ تغییر اطلاعات", callback_data="order:edit"),
        InlineKeyboardButton("❌ از خرید منصرف شدم", callback_data="order:cancel")
    )
    return keyboard

def order_edit_keyboard(field: str) -> InlineKeyboardMarkup:
    """کیبورد ویرایش اطلاعات سفارش - حذف دکمه گذر"""
    keyboard = InlineKeyboardMarkup(row_width=1)
    keyboard.add(InlineKeyboardButton("✏️ ویرایش", callback_data=f"order:edit_field:{field}"))
    return keyboard

def build_order_summary(user_id: int, order_data: dict) -> str:
    """ساخت خلاصه سفارش"""
    cart_text, total = build_cart_text(user_id)
    
    return (
        f"{cart_text}\n\n"
        "📋 <b>اطلاعات گیرنده:</b>\n"
        f"🧑🏻 نام: {order_data.get('fullname', 'ثبت نشده')}\n"
        f"📱 شماره: {order_data.get('phone', 'ثبت نشده')}\n"
        f"📍 آدرس: {order_data.get('address', 'ثبت نشده')}\n"
        f"📮 کد پستی: {order_data.get('postalcode', 'ثبت نشده')}\n"
        f"📧 ایمیل: {order_data.get('email', 'ثبت نشده')}\n\n"
        "آیا اطلاعات فوق صحیح است؟"
    )

def payment_keyboard() -> InlineKeyboardMarkup:
    """کیبورد پرداخت با زرین پال"""
    keyboard = InlineKeyboardMarkup(row_width=2)
    keyboard.add(
        InlineKeyboardButton("💳 پرداخت با زرین پال", callback_data="payment:zarinpal"),
        InlineKeyboardButton("✅انجام شد", callback_data="payment:done")
    )
    keyboard.add(InlineKeyboardButton("❌ از خرید منصرف شدم", callback_data="order:cancel"))
    return keyboard

def order_history_keyboard() -> InlineKeyboardMarkup:
    """کیبورد تاریخچه سفارشات"""
    keyboard = InlineKeyboardMarkup(row_width=1)
    keyboard.add(InlineKeyboardButton("🔙 بازگشت به منوی اصلی", callback_data="main_menu"))
    return keyboard

def build_order_history_text(user_id: int) -> str:
    """ساخت متن تاریخچه سفارشات"""
    orders = ORDER_HISTORY.get(user_id, [])
    
    if not orders:
        return "📝 شما تاکنون هیچ سفارشی ثبت نکرده‌اید."
    
    text = "📋 <b>تاریخچه سفارشات شما:</b>\n\n"
    
    for i, order in enumerate(reversed(orders), 1):
        text += f"🛍️ <b>سفارش #{i}</b>\n"
        text += f"📦 کد پیگیری: {order.get('tracking_code', 'نامشخص')}\n"
        text += f"📅 تاریخ: {order.get('date', 'نامشخص')}\n"
        text += f"💰 مبلغ: {money(order.get('total', 0))}\n"
        text += f"📦 تعداد آیتم‌ها: {order.get('item_count', 0)}\n"
        text += "─" * 20 + "\n\n"
    
    return text

#------------------هندلر ها----------------------
@bot.message_handler(commands=["start"])
def start_cmd(message):
    user = message.from_user
    user_id = user.id
    logger.info(f"/start from @{user.username} (ID: {user_id})")
    
    # اگر کاربر قبلا پروفایل داشته باشد
    if user_id in USER_PROFILES:
        profile = USER_PROFILES[user_id]
        bot.send_message(
            message.chat.id, 
            f"سلام {user.first_name} عزیز! به فروشگاه جذاب تلگرامی خوش آمدید 🎇🎇\n\n"
            f"پروفایل شما از قبل موجود است:\n\n"
            f"🧑🏻 نام: {profile.get('fullname', 'ثبت نشده')}\n"
            f"📱 شماره: {profile.get('phone', 'ثبت نشده')}\n"
            f"📍 آدرس: {profile.get('address', 'ثبت نشده')}\n"
            f"📮 کد پستی: {profile.get('postalcode', 'ثبت نشده')}\n"
            f"📧 ایمیل: {profile.get('email', 'ثبت نشده')}\n\n"
            "می‌توانید پروفایل را ویرایش کنید یا به خرید ادامه دهید:",
            reply_markup=main_reply_keyboard()
        )
    else:
        bot.send_message(
            message.chat.id, 
            f"سلام {user.first_name} عزیز! به فروشگاه جذاب تلگرامی خوش آمدید 🎇🎇\n"
            "لطفاً برای استفاده از ربات پروفایل خود را کامل کنید:",
            reply_markup=main_reply_keyboard()
        )

@bot.message_handler(commands=["catalog"])
def catalog_cmd(message):
    bot.send_message(message.chat.id, "لیست محصولات:", 
                   reply_markup=catalog_paginated_keyboard(0))

@bot.message_handler(commands=["cart"])
def cart_cmd(message):
    text, _ = build_cart_text(message.from_user.id)
    bot.send_message(message.chat.id, text, 
                   reply_markup=cart_keyboard())

@bot.message_handler(commands=["favorites"])
def favorites_cmd(message):
    text = build_favorites_text(message.from_user.id)
    bot.send_message(message.chat.id, text, 
                   reply_markup=favorites_keyboard())

@bot.message_handler(commands=["help"])
def help_cmd(message):
    help_text = build_help_text()
    bot.send_message(message.chat.id, help_text, 
                   reply_markup=help_keyboard())

@bot.message_handler(func=lambda message: True)
def handle_text_messages(message):
    """هندلر پیام‌های متنی و منوی شناور"""
    text = message.text.strip()
    user_id = message.from_user.id
    
    if text == "🧑🏻 پروفایل":
        if user_id in USER_PROFILES:
            profile = USER_PROFILES[user_id]
            bot.send_message(
                message.chat.id,
                f"پروفایل شما:\n\n"
                f"🧑🏻 نام: {profile.get('fullname', 'ثبت نشده')}\n"
                f"📱 شماره: {profile.get('phone', 'ثبت نشده')}\n"
                f"📍 آدرس: {profile.get('address', 'ثبت نشده')}\n"
                f"📮 کد پستی: {profile.get('postalcode', 'ثبت نشده')}\n"
                f"📧 ایمیل: {profile.get('email', 'ثبت نشده')}",
                reply_markup=profile_completion_keyboard()
            )
        else:
            PROFILE_FLOW[user_id] = {"step": "fullname", "profile": {}}
            bot.send_message(message.chat.id, "نام و نام خانوادگی خود را وارد کنید:", reply_markup=remove_reply_keyboard())
    
    elif text == "📦 محصولات":
        bot.send_message(message.chat.id, "لیست محصولات:", reply_markup=catalog_paginated_keyboard(0))
    
    elif text == "🛒 سبد خرید":
        text, _ = build_cart_text(user_id)
        bot.send_message(message.chat.id, text, reply_markup=cart_keyboard())
    
    elif text == "❤️ علاقه‌مندی‌ها":
        text = build_favorites_text(user_id)
        bot.send_message(message.chat.id, text, reply_markup=favorites_keyboard())
    
    elif text == "📋 تاریخچه سفارشات":
        text = build_order_history_text(user_id)
        bot.send_message(message.chat.id, text, reply_markup=order_history_keyboard())
    
    elif text == "🎮 سرگرمی":
        bot.send_message(message.chat.id, "🎮 بخش سرگرمی‌ها", reply_markup=entertainment_keyboard())
    
    elif text == "🎫 درباره ما":
        text = build_about_us_text()
        bot.send_message(message.chat.id, text, reply_markup=about_us_keyboard())
    
    elif text == "🏠 منوی اصلی":
        send_main_menu(message.chat.id)
    
    elif text == "📞 پشتیبانی":
        support_text = (
            "📞 پشتیبانی\n\n"
            "برای ارتباط با پشتیبانی:\n"
            "• ایمیل: support@example.com\n"
            "• تلفن: ۰۲۱-۱۲۳۴۵۶۷۸\n"
            "• ساعت پاسخگویی: ۹ صبح تا ۵ عصر"
        )
        bot.send_message(message.chat.id, support_text, reply_markup=main_reply_keyboard())
    
    elif text == "📖 راهنما":
        help_text = build_help_text()
        bot.send_message(message.chat.id, help_text, reply_markup=help_keyboard())
    
    elif text == "🔙 بازگشت":
        bot.send_message(message.chat.id, "به منوی اصلی بازگشتید.", reply_markup=main_reply_keyboard())
    
    elif text == "📦 ادامه خرید":
        bot.send_message(message.chat.id, "لیست محصولات:", reply_markup=catalog_paginated_keyboard(0))
    
    else:
        # اگر پیام جزو منو نبود، به هندلر پروفایل بسپار
        if user_id in PROFILE_FLOW:
            handle_profile_steps(message)
        elif user_id in ORDER_FLOW:
            handle_order_steps(message)

@bot.callback_query_handler(func=lambda call: True)
def handle_callbacks(call):
    try:
        logger.info(f"Callback received: {call.data} from user {call.from_user.id}")
        data = call.data
        user_id = call.from_user.id
        
        if data == "profile:start":
            PROFILE_FLOW[user_id] = {"step": "fullname", "profile": {}}
            bot.answer_callback_query(call.id, "لطفا نام خود را وارد کنید")
            bot.send_message(call.message.chat.id, "نام و نام خانوادگی خود را وارد کنید:", reply_markup=remove_reply_keyboard())
            return
            
        elif data.startswith("profile:back:"):
            parts = data.split(":")
            if len(parts) >= 3:
                prev_step = parts[2]
                if user_id in PROFILE_FLOW:
                    PROFILE_FLOW[user_id]["step"] = prev_step
                    
                prompts = {
                    "fullname": "نام و نام خانوادگی خود را وارد کنید:",
                    "phone": "شماره تماس را وارد کنید:",
                    "address": "آدرس دقیق ارسال محصول را وارد کنید:",
                    "postalcode": " کد پستی را وارد کنید:",
                    "email": "آدرس ایمیل را وارد کنید:",
                }
                
                if prev_step in prompts:
                    bot.edit_message_text(
                        prompts[prev_step],
                        chat_id=call.message.chat.id,
                        message_id=call.message.message_id,
                        reply_markup=profile_step_keyboard_with_skip(prev_step)
                    )
                    bot.answer_callback_query(call.id)
            return
            
        elif data.startswith("profile:skip:"):
            parts = data.split(":")
            if len(parts) >= 3:
                step_to_skip = parts[2]
                if user_id in PROFILE_FLOW:
                    # مقدار پیش فرض برای فیلدهای رد شده
                    default_values = {
                        "phone": "ثبت نشده",
                        "address": "ثبت نشده", 
                        "postalcode": "ثبت نشده",
                        "email": "ثبت نشده"
                    }
                    
                    PROFILE_FLOW[user_id]["profile"][step_to_skip] = default_values.get(step_to_skip, "ثبت نشده")
                    
                    # به مرحله بعد برو
                    next_steps = {
                        "phone": "address",
                        "address": "postalcode", 
                        "postalcode": "email",
                        "email": "complete"
                    }
                    
                    if step_to_skip in next_steps:
                        next_step = next_steps[step_to_skip]
                        if next_step == "complete":
                            # پروفایل تکمیل شد
                            profile = PROFILE_FLOW[user_id]["profile"]
                            USER_PROFILES[user_id] = profile
                            bot.send_message(call.message.chat.id, build_profile_summary(profile), 
                                          reply_markup=profile_completion_keyboard())
                            del PROFILE_FLOW[user_id]
                        else:
                            PROFILE_FLOW[user_id]["step"] = next_step
                            prompts = {
                                "address": "آدرس دقیق ارسال محصول را وارد کنید:",
                                "postalcode": "کد پستی را وارد کنید:",
                                "email": "آدرس ایمیل را وارد کنید:"
                            }
                            if next_step in prompts:
                                bot.send_message(call.message.chat.id, prompts[next_step], 
                                           reply_markup=profile_step_keyboard_with_skip(next_step))
            
            bot.answer_callback_query(call.id, "این مرحله رد شد")
            return

        elif data == "profile:edit":
            # شروع ویرایش پروفایل
            bot.send_message(call.message.chat.id, "چه قسمتی از پروفایل را می‌خواهید ویرایش کنید؟", 
                           reply_markup=profile_edit_keyboard())
            bot.answer_callback_query(call.id)
            return

        elif data.startswith("profile:edit:"):
            # شروع ویرایش بخش خاصی از پروفایل
            parts = data.split(":")
            if len(parts) >= 3:
                field_to_edit = parts[2]
                
                # اگر کاربر پروفایل قبلی داره، اطلاعات رو نگه دار
                existing_profile = {}
                if user_id in PROFILE_FLOW and "profile" in PROFILE_FLOW[user_id]:
                    existing_profile = PROFILE_FLOW[user_id]["profile"]  
                elif user_id in USER_PROFILES:
                    existing_profile = USER_PROFILES[user_id]
                
                PROFILE_FLOW[user_id] = {
                    "step": field_to_edit, 
                    "profile": existing_profile, 
                    "editing_single_field": True,
                    "field_to_edit": field_to_edit
                }
                
                edit_prompts = {
                    "fullname": "نام جدید خود را وارد کنید:",
                    "phone": "شماره تماس جدید را وارد کنید:",
                    "address": "آدرس جدید را وارد کنید:",
                    "postalcode": "کد پستی جدید را وارد کنید:",
                    "email": "ایمیل جدید را وارد کنید:"
                }
                
                if field_to_edit in edit_prompts:
                    bot.send_message(call.message.chat.id, edit_prompts[field_to_edit], reply_markup=remove_reply_keyboard())
                    bot.answer_callback_query(call.id)
            return
               
        elif data == "catalog":
            # حذف پیام فعلی و ارسال پیام جدید با صفحه‌بنی
            try:
                bot.delete_message(call.message.chat.id, call.message.message_id)
            except:
                pass
            
            bot.send_message(
                call.message.chat.id,
                "لیست محصولات:",
                reply_markup=catalog_paginated_keyboard(0)
            )
            bot.answer_callback_query(call.id)
            return
            
        elif data.startswith("prod:"):
            parts = data.split(":")
            if len(parts) >= 2:
                pid = int(parts[1])
                product = PRODUCTS.get(pid)
                if not product:
                    bot.answer_callback_query(call.id, "محصولی یافت نشد")
                    return
                
                # ارسال اطلاعات محصول
                send_product_details(call.message.chat.id, pid)
                
                # حذف پیام کاتالوگ
                try:
                    bot.delete_message(call.message.chat.id, call.message.message_id)
                except:
                    pass
                
            bot.answer_callback_query(call.id)
            return
            
        elif data.startswith("nav:prev:"):
            parts = data.split(":")
            if len(parts) >= 3:
                current_pid = int(parts[2])
                prev_pid = current_pid - 1
                
                # چک کردن محدوده محصولات
                if prev_pid < 1:
                    prev_pid = len(PRODUCTS)  # به آخرین محصول برو
                
                send_product_details(call.message.chat.id, prev_pid, call.message.message_id)
                bot.answer_callback_query(call.id, "محصول قبلی")
            return
            
        elif data.startswith("nav:next:"):
            parts = data.split(":")
            if len(parts) >= 3:
                current_pid = int(parts[2])
                next_pid = current_pid + 1
                
                # چک کردن محدوده محصولات
                if next_pid > len(PRODUCTS):
                    next_pid = 1  # به اولین محصول برو
                
                send_product_details(call.message.chat.id, next_pid, call.message.message_id)
                bot.answer_callback_query(call.id, "محصول بعدی")
            return
            
        elif data.startswith("nav:catalog:"):
            parts = data.split(":")
            direction = parts[2]
            current_page = int(parts[3]) if len(parts) > 3 else 0
            
            if direction == "next":
                current_page += 1
            else:
                current_page -= 1
            
            # محاسبه تعداد کل صفحات
            items_per_page = 10
            total_pages = (len(PRODUCTS) + items_per_page - 1) // items_per_page
            
            # محدود کردن صفحه به محدوده مجاز
            current_page = max(0, min(current_page, total_pages - 1))
            
            # ویرایش کیبورد
            try:
                bot.edit_message_reply_markup(
                    chat_id=call.message.chat.id,
                    message_id=call.message.message_id,
                    reply_markup=catalog_paginated_keyboard(current_page)
                )
            except Exception as e:
                logger.error(f"Error editing catalog: {e}")
            
            bot.answer_callback_query(call.id)
            return
            
        elif data.startswith("favorites:add:"):
            parts = data.split(":")
            if len(parts) >= 3:
                pid = int(parts[2])
                if pid in FAVORITES[user_id]:
                    FAVORITES[user_id].remove(pid)
                    bot.answer_callback_query(call.id, "از علاقه‌مندی‌ها حذف شد ❤️")
                else:
                    FAVORITES[user_id].add(pid)
                    bot.answer_callback_query(call.id, "به علاقه‌مندی‌ها اضافه شد ❤️")
            return
            
        elif data == "favorites:view":
            text = build_favorites_text(user_id)
            bot.edit_message_text(
                text,
                chat_id=call.message.chat.id,
                message_id=call.message.message_id,
                reply_markup=favorites_keyboard(),
                parse_mode="HTML"
            )
            bot.answer_callback_query(call.id)
            return
            
        elif data == "cart:view":
            text, _ = build_cart_text(user_id)
            try:
                bot.edit_message_text(
                    text,
                    chat_id=call.message.chat.id,
                    message_id=call.message.message_id,
                    reply_markup=cart_keyboard(),
                    parse_mode="HTML"
                )
            except:
                bot.send_message(call.message.chat.id, text, reply_markup=cart_keyboard())
            bot.answer_callback_query(call.id)
            return
            
        elif data == "cart:clear":
            CARTS[user_id].clear()
            text, _ = build_cart_text(user_id)
            bot.edit_message_text(
                text,
                chat_id=call.message.chat.id,
                message_id=call.message.message_id,
                reply_markup=cart_keyboard(),
                parse_mode="HTML"
            )
            bot.answer_callback_query(call.id, "سبد خالی شد")
            return
            
        elif data.startswith("cart:add:"):
            parts = data.split(":")
            if len(parts) >= 3:
                pid = int(parts[2])
                CARTS[user_id][pid] += 1
                product = PRODUCTS.get(pid)
                if product:
                    bot.answer_callback_query(call.id, f"{product['name']} به سبد خرید اضافه شد 🛒")
                else:
                    bot.answer_callback_query(call.id, "به سبد خرید اضافه شد")
            return
            
        elif data == "checkout":
            if not CARTS[user_id]:
                bot.answer_callback_query(call.id, "سبد شما خالی است")
                return
                
            # بررسی آیا کاربر پروفایل کامل دارد
            if user_id in USER_PROFILES:
                profile = USER_PROFILES[user_id]
                ORDER_FLOW[user_id] = {
                    "step": "confirm", 
                    "order": profile.copy(),
                    "message_id": call.message.message_id
                }
                
                # نمایش خلاصه سفارش برای تأیید
                text = build_order_summary(user_id, profile)
                bot.send_message(call.message.chat.id, text, 
                               reply_markup=order_confirmation_keyboard(), parse_mode="HTML")
            else:
                ORDER_FLOW[user_id] = {
                    "step": "fullname", 
                    "order": {},
                    "message_id": call.message.message_id
                }
                bot.send_message(call.message.chat.id, "نام و نام خانوادگی گیرنده را وارد کنید:", reply_markup=remove_reply_keyboard())
            
            bot.answer_callback_query(call.id)
            return

        elif data == "order:confirm":
            # کاربر اطلاعات را تأیید کرده
            if user_id not in ORDER_FLOW:
                bot.answer_callback_query(call.id, "خطا در پردازش سفارش")
                return
                
            order_data = ORDER_FLOW[user_id]["order"]
            cart_text, total = build_cart_text(user_id)
            
            # تولید کد پیگیری
            tracking_code = str(uuid.uuid4())[:8].upper()
            
            # ارسال اطلاعات پرداخت
            payment_text = (
                f"{cart_text}\n\n"
                "💳 <b>روش پرداخت:</b>\n\n"
                f"💰 <b>مبلغ قابل پرداخت: {money(total)}</b>\n\n"
                "لطفاً یکی از روش‌های پرداخت زیر را انتخاب کنید:"
            )
            
            bot.send_message(call.message.chat.id, payment_text, parse_mode="HTML", reply_markup=payment_keyboard())
            
            # تغییر وضعیت به انتظار پرداخت
            ORDER_FLOW[user_id]["step"] = "payment"
            ORDER_FLOW[user_id]["tracking_code"] = tracking_code
            
            bot.answer_callback_query(call.id)
            return
            
        elif data == "order:edit":
            # کاربر می‌خواهد اطلاعات را ویرایش کند
            if user_id not in ORDER_FLOW:
                bot.answer_callback_query(call.id, "خطا در پردازش سفارش")
                return
                
            ORDER_FLOW[user_id]["step"] = "fullname"
            bot.send_message(call.message.chat.id, "نام و نام خانوادگی گیرنده را وارد کنید:", reply_markup=remove_reply_keyboard())
            bot.answer_callback_query(call.id)
            return
            
        elif data == "order:cancel":
            # کاربر از خرید منصرف شده
            if user_id in ORDER_FLOW:
                del ORDER_FLOW[user_id]
            
            bot.answer_callback_query(call.id, "سفارش لغو شد")
            send_main_menu(call.message.chat.id)
            return
            
        elif data.startswith("order:edit_field:"):
            # کاربر می‌خواهد فیلد خاصی را ویرایش کند
            parts = data.split(":")
            if len(parts) >= 3:
                field = parts[2]
                ORDER_FLOW[user_id]["step"] = field
                field_prompts = {
                    "fullname": "نام و نام خانوادگی گیرنده را وارد کنید:",
                    "phone": "شماره تماس گیرنده را وارد کنید:",
                    "address": "آدرس دقیق ارسال را وارد کنید:",
                    "postalcode": "کد پستی را وارد کنید:",
                    "email": "ایمیل گیرنده را وارد کنید:"
                }
                
                if field in field_prompts:
                    bot.send_message(call.message.chat.id, field_prompts[field], reply_markup=remove_reply_keyboard())
            bot.answer_callback_query(call.id)
            return
            
        elif data == "payment:zarinpal":
            # کاربر درگاه زرین پال را انتخاب کرده
            if user_id in ORDER_FLOW and ORDER_FLOW[user_id]["step"] == "payment":
                order_data = ORDER_FLOW[user_id]["order"]
                cart_text, total = build_cart_text(user_id)
                tracking_code = ORDER_FLOW[user_id]["tracking_code"]
                
                # شبیه‌سازی درگاه پرداخت زرین پال
                payment_url = f"https://zarinpal.com/payment/{tracking_code}"
                
                payment_text = (
                    f"{cart_text}\n\n"
                    "💳 <b>پرداخت از طریق زرین پال</b>\n\n"
                    f"💰 <b>مبلغ قابل پرداخت: {money(total)}</b>\n\n"
                    f"🔗 لینک پرداخت: {payment_url}\n\n"
                    "پس از پرداخت، دکمه تأیید پرداخت را بزنید."
                )
                
                bot.send_message(call.message.chat.id, payment_text, parse_mode="HTML", reply_markup=payment_keyboard())
                bot.answer_callback_query(call.id, "لینک پرداخت زرین پال تولید شد")
            return
            
        elif data == "payment:done":
            # کاربر ادعا کرده که پرداخت کرده
            if user_id in ORDER_FLOW and ORDER_FLOW[user_id]["step"] == "payment":
                order_data = ORDER_FLOW[user_id]["order"]
                cart_text, total = build_cart_text(user_id)
                tracking_code = ORDER_FLOW[user_id]["tracking_code"]
                
                # ذخیره سفارش در تاریخچه
                order_details = {
                    "tracking_code": tracking_code,
                    "total": total,
                    "item_count": sum(CARTS[user_id].values()),
                    "date": "امروز",
                    "items": dict(CARTS[user_id])
                }
                
                ORDER_HISTORY[user_id].append(order_details)
                
                # ارسال تأییدیه و کد پیگیری
                bot.send_message(
                    call.message.chat.id,
                    f"✅ پرداخت شما تأیید شد!\n\n"
                    f"📦 کد پیگیری سفارش شما: <code>{tracking_code}</code>\n\n"
                    f"سفارش شما در حال پردازش است و به زودی ارسال خواهد شد.\n"
                    f"با تشکر از خرید شما! 🙏",
                    parse_mode="HTML"
                )
                
                # پاک کردن سبد خرید
                CARTS[user_id].clear()
                
                # حذف کاربر از جریان سفارش
                del ORDER_FLOW[user_id]
                
                # نمایش دکمه بازگشت به منوی اصلی
                bot.send_message(
                    call.message.chat.id,
                    "برای بازگشت به منوی اصلی از دکمه زیر استفاده کنید:",
                    reply_markup=InlineKeyboardMarkup().add(
                        InlineKeyboardButton("🏠 بازگشت به منوی اصلی", callback_data="main_menu")
                    )
                )
            bot.answer_callback_query(call.id)
            return

        elif data == "main_menu":
            # بازگشت به منوی اصلی
            send_main_menu(call.message.chat.id)
            bot.answer_callback_query(call.id)
            return
        
        elif data == "support":
            support_text = (
                "📞 پشتیبانی\n\n"
                "برای ارتباط با پشتیبانی:\n"
                "• ایمیل: support@example.com\n"
                "• تلفن: ۰۲۱-۱۲۳۴۵۶۷۸\n"
                "• ساعت پاسخگویی: ۹ صبح تا ۵ عصر"
            )
            bot.answer_callback_query(call.id, "اطلاعات پشتیبانی")
            bot.send_message(call.message.chat.id, support_text, reply_markup=main_reply_keyboard())
            return
        
        elif data == "help:view":
            help_text = build_help_text()
            bot.edit_message_text(
                help_text,
                chat_id=call.message.chat.id,
                message_id=call.message.message_id,
                reply_markup=help_keyboard(),
                parse_mode="HTML"
            )
            bot.answer_callback_query(call.id)
            return
        
        elif data == "entertainment":
            # بخش سرگرمی‌ها
            bot.send_message(call.message.chat.id, "🎮 بخش سرگرمی‌ها", reply_markup=entertainment_keyboard())
            bot.answer_callback_query(call.id)
            return
        
        elif data == "about_us":
            # بخش درباره ما
            text = build_about_us_text()
            bot.send_message(call.message.chat.id, text, reply_markup=about_us_keyboard())
            bot.answer_callback_query(call.id)
            return
            
        elif data == "order_history":
            # بخش تاریخچه سفارشات
            text = build_order_history_text(user_id)
            bot.send_message(call.message.chat.id, text, reply_markup=order_history_keyboard())
            bot.answer_callback_query(call.id)
            return
        
        # هندلرهای مربوط به سرگرمی‌ها
        elif data == "rps":
            # شروع بازی سنگ کاغذ قیچی
            if user_id not in user_data:
                user_data[user_id] = {
                    'name': 'بازیکن',
                    'score': {'rps': 0, 'guess': 0},
                    'history': [],
                    'memories': [],
                    'rps_round': 0,
                    'rps_user_score': 0,
                    'rps_bot_score': 0,
                    'guess_attempts': 0
                }
            user_data[user_id].update({'rps_round': 0, 'rps_user_score': 0, 'rps_bot_score': 0})
            send_rps_options(user_id, 1)
            bot.answer_callback_query(call.id)
            return
            
        elif data in ["rock", "paper", "scissors"]:
            # پردازش انتخاب کاربر در بازی
            if user_id in user_data:
                handle_rps_turn(user_id, data)
            bot.answer_callback_query(call.id)
            return
            
        elif data == "guess":
            # شروع بازی حدس عدد
            markup = start_guess_game(user_id)
            
            bot.send_message(
                call.message.chat.id,
                "🎮 بازی حدس عدد\n\n"
                "یک عدد بین ۱ تا ۱۰۰ حدس بزن! (حداکثر ۵ تلاش)\n\n"
                f"📊 تلاش‌های باقیمانده: ۵",
                reply_markup=markup
            )
            bot.answer_callback_query(call.id)
            return
            
        elif data == "history":
            # نمایش تاریخچه بازی‌ها
            if user_id in user_data:
                history = user_data[user_id].get('history', [])
                if history:
                    text = "📜 تاریخچه بازی‌های شما:\n\n" + "\n".join(history[-10:])  # آخرین 10 بازی
                else:
                    text = "📝 هنوز بازی نکرده‌اید!"
            else:
                text = "📝 هنوز بازی نکرده‌اید!"
            
            # ایجاد کیبورد با دکمه بازگشت
            markup = InlineKeyboardMarkup()
            markup.add(InlineKeyboardButton("🔙 بازگشت به سرگرمی", callback_data="entertainment"))
            
            bot.send_message(call.message.chat.id, text, reply_markup=markup)
            bot.answer_callback_query(call.id)
            return
            
        elif data == "guide":
            # راهنمایی
            guide_text = (
                "🎮 راهنمای سرگرمی‌ها\n\n"
                "• 🎮 سنگ‌کاغذ‌قیچی: بازی کلاسیک در 3 دور\n"
                "• 🔢 حدس عدد: عدد بین 1-100 را در 5 تلاش حدس بزن\n"
                "   - اگر عددتان کوچک‌تر است: ⬆️ عدد بزرگ‌تری حدس بزن\n"
                "   - اگر عددتان بزرگ‌تر است: ⬇️ عدد کوچک‌تری حدس بزن\n"
                "• 📜 تاریخچه بازی: نتایج بازی‌های گذشته\n\n"
                "از بازی لذت ببرید! 🎯"
            )
            
            # ایجاد کیبورد با دکمه بازگشت
            markup = InlineKeyboardMarkup()
            markup.add(InlineKeyboardButton("🔙 بازگشت به سرگرمی", callback_data="entertainment"))
            
            bot.send_message(call.message.chat.id, guide_text, reply_markup=markup)
            bot.answer_callback_query(call.id)
            return
        
        elif data == "noop":
            # هیچ عملی انجام نده
            bot.answer_callback_query(call.id)
            return
        
    except Exception as e:
        logger.error(f"Error in callback handler: {e}")
        bot.answer_callback_query(call.id, "خطایی رخ داد. دوباره تلاش کنید")

@bot.message_handler(func=lambda message: message.from_user.id in PROFILE_FLOW)
def handle_profile_steps(message):
    try:
        user_id = message.from_user.id
        state = PROFILE_FLOW.get(user_id)
        
        if not state:
            return
            
        step = state["step"]
        text = message.text.strip()
        is_editing_single = state.get("editing_single_field", False)
        field_to_edit = state.get("field_to_edit", "")
        
        # پردازش بر اساس مرحله
        if step == "fullname":
            if len(text) < 3:
                bot.reply_to(message, "نام و نام خانوادگی معتبر وارد کنید: (حداقل 3 کاراکتر)", reply_markup=remove_reply_keyboard())
                return
                
            state["profile"]["fullname"] = text
            
            if is_editing_single:
                complete_single_field_edit(message, state, user_id)
            else:
                state["step"] = "phone"
                bot.reply_to(message, "شماره تماس را وارد کنید:", reply_markup=profile_step_keyboard_with_skip("phone"))
                
        elif step == "phone":
            phone = text.replace(" ", "")
            if not (phone.startswith("09") and 11 <= len(phone) <= 15) and text != "ثبت نشده":
                bot.reply_to(message, "شماره تماس معتبر نیست. دوباره ارسال کنید:", 
                           reply_markup=profile_step_keyboard_with_skip("phone"))
                return
                
            state["profile"]["phone"] = text
            
            if is_editing_single:
                complete_single_field_edit(message, state, user_id)
            else:
                state["step"] = "address"
                bot.reply_to(message, "آدرس دقیق ارسال محصول را وارد کنید:", reply_markup=profile_step_keyboard_with_skip("address"))
                
        elif step == "address":
            if len(text) < 5 and text != "ثبت نشده":
                bot.reply_to(message, "آدرس خیلی کوتاه است. لطفاً کامل‌تر وارد کنید:",
                           reply_markup=profile_step_keyboard_with_skip("address"))
                return
                
            state["profile"]["address"] = text
            
            if is_editing_single:
                complete_single_field_edit(message, state, user_id)
            else:
                state["step"] = "postalcode"
                bot.reply_to(message, "کد پستی را وارد کنید:", reply_markup=profile_step_keyboard_with_skip("postalcode"))
                
        elif step == "postalcode":
            if (not text.isdigit() or len(text) not in (5, 10)) and text != "ثبت نشده":
                bot.reply_to(message, "کد پستی معتبر نیست. لطفاً دوباره وارد کنید:",
                           reply_markup=profile_step_keyboard_with_skip("postalcode"))
                return
                
            state["profile"]["postalcode"] = text
            
            if is_editing_single:
                complete_single_field_edit(message, state, user_id)
            else:
                state["step"] = "email"
                bot.reply_to(message, "آدرس ایمیل را وارد کنید:", reply_markup=profile_step_keyboard_with_skip("email"))
                
        elif step == "email":
            if ("@" not in text or "." not in text) and text != "ثبت نشده":
                bot.reply_to(message, "ایمیل معتبر نیست. لطفاً دوباره وارد کنید:",
                           reply_markup=profile_step_keyboard_with_skip("email"))
                return
                
            state["profile"]["email"] = text
            
            if is_editing_single:
                complete_single_field_edit(message, state, user_id)
            else:
                # تکمیل پروفایل در حالت عادی
                profile = state["profile"]
                USER_PROFILES[user_id] = profile
                bot.reply_to(message, build_profile_summary(profile), reply_markup=profile_completion_keyboard())
                # حذف کاربر از جریان پروفایل
                if user_id in PROFILE_FLOW:
                    del PROFILE_FLOW[user_id]
                    
    except Exception as e:
        logger.error(f"Error in profile handler: {e}")
        bot.reply_to(message, "خطایی رخ داد. لطفاً دوباره تلاش کنید.")

def handle_order_steps(message):
    """پردازش مراحل ثبت سفارش"""
    try:
        user_id = message.from_user.id
        state = ORDER_FLOW.get(user_id)
        
        if not state:
            return
            
        step = state["step"]
        text = message.text.strip()
        
        # پردازش بر اساس مرحله
        if step == "fullname":
            if len(text) < 3:
                bot.reply_to(message, "نام و نام خانوادگی معتبر وارد کنید: (حداقل 3 کاراکتر)", reply_markup=remove_reply_keyboard())
                return
                
            state["order"]["fullname"] = text
            state["step"] = "phone"
            bot.reply_to(message, "شماره تماس گیرنده را وارد کنید:", reply_markup=order_edit_keyboard("phone"))
                
        elif step == "phone":
            phone = text.replace(" ", "")
            if not (phone.startswith("09") and 11 <= len(phone) <= 15) and text != "ثبت نشده":
                bot.reply_to(message, "شماره تماس معتبر نیست. دوباره ارسال کنید:", 
                           reply_markup=order_edit_keyboard("phone"))
                return
                
            state["order"]["phone"] = text
            state["step"] = "address"
            bot.reply_to(message, "آدرس دقیق ارسال را وارد کنید:", reply_markup=order_edit_keyboard("address"))
                
        elif step == "address":
            if len(text) < 5 and text != "ثبت نشده":
                bot.reply_to(message, "آدرس خیلی کوتاه است. لطفاً کامل‌تر وارد کنید:",
                           reply_markup=order_edit_keyboard("address"))
                return
                
            state["order"]["address"] = text
            state["step"] = "postalcode"
            bot.reply_to(message, "کد پستی را وارد کنید:", reply_markup=order_edit_keyboard("postalcode"))
                
        elif step == "postalcode":
            if (not text.isdigit() or len(text) not in (5, 10)) and text != "ثبت نشده":
                bot.reply_to(message, "کد پستی معتبر نیست. لطفاً دوباره وارد کنید:",
                           reply_markup=order_edit_keyboard("postalcode"))
                return
                
            state["order"]["postalcode"] = text
            state["step"] = "email"
            bot.reply_to(message, "ایمیل گیرنده را وارد کنید:", reply_markup=order_edit_keyboard("email"))
                
        elif step == "email":
            if ("@" not in text or "." not in text) and text != "ثبت نشده":
                bot.reply_to(message, "ایمیل معتبر نیست. لطفاً دوباره وارد کنید:",
                           reply_markup=order_edit_keyboard("email"))
                return
                
            state["order"]["email"] = text
            state["step"] = "confirm"
            
            # نمایش خلاصه سفارش برای تأیید
            text = build_order_summary(user_id, state["order"])
            bot.reply_to(message, text, reply_markup=order_confirmation_keyboard(), parse_mode="HTML")
                    
    except Exception as e:
        logger.error(f"Error in order handler: {e}")
        bot.reply_to(message, "خطایی رخ داد. لطفاً دوباره تلاش کنید.")

@bot.message_handler(content_types=['photo'])
def handle_receipt_photo(message):
    """پردازش عکس فیش پرداختی"""
    user_id = message.from_user.id
    
    if user_id in ORDER_FLOW and ORDER_FLOW[user_id]["step"] == "payment":
        # دریافت کد پیگیری
        tracking_code = ORDER_FLOW[user_id].get("tracking_code", "نامشخص")
        
        # ذخیره سفارش در تاریخچه
        order_details = {
            "tracking_code": tracking_code,
            "total": build_cart_text(user_id)[1],
            "item_count": sum(CARTS[user_id].values()),
            "date": "امروز",
            "items": dict(CARTS[user_id])
        }
        
        ORDER_HISTORY[user_id].append(order_details)
        
        # ارسال تأییدیه و کد پیگیری
        bot.reply_to(message, 
                   f"✅ پرداخت شما تأیید شد!\n\n"
                   f"📦 کد پیگیری سفارش شما: <code>{tracking_code}</code>\n\n"
                   f"سفارش شما در حال پردازش است و به زودی ارسال خواهد شد.\n"
                   f"با تشکر از خرید شما! 🙏")
        
        # پاک کردن سبد خرید
        CARTS[user_id].clear()
        
        # حذف کاربر از جریان سفارش
        del ORDER_FLOW[user_id]
    else:
        bot.reply_to(message, "لطفاً ابتدا فرآیند خرید را تکمیل کنید.")

# ------------------- هندلر بازی حدس عدد -------------------
@bot.message_handler(func=lambda message: message.from_user.id in user_data and 'target' in user_data[message.from_user.id])
def handle_guess_number(message):
    """پردازش حدس عدد کاربر"""
    user_id = message.from_user.id
    text = message.text.strip()
    
    try:
        # تبدیل متن به عدد
        guess = int(text)
        
        # بررسی محدوده عدد
        if guess < 1 or guess > 100:
            bot.reply_to(message, "لطفاً یک عدد بین ۱ تا ۱۰۰ وارد کنید!")
            return
        
        # پردازش حدس کاربر
        result, message_text = handle_guess_turn(user_id, guess)
        
        if result == "win":
            # کاربر برنده شده
            bot.reply_to(message, message_text)
            bot.send_message(
                message.chat.id,
                "🎮 به بخش سرگرمی بازگشتید.",
                reply_markup=entertainment_keyboard()
            )
            
        elif result == "lose":
            # کاربر بازنده شده
            bot.reply_to(message, message_text)
            bot.send_message(
                message.chat.id,
                "🎮 به بخش سرگرمی بازگشتید.",
                reply_markup=entertainment_keyboard()
            )
            
        elif result == "continue":
            # بازی ادامه دارد
            markup = InlineKeyboardMarkup()
            markup.add(InlineKeyboardButton("🔙 بازگشت به سرگرمی", callback_data="entertainment"))
            
            bot.reply_to(message, message_text, reply_markup=markup)
            
    except ValueError:
        # اگر کاربر عدد معتبر وارد نکرده باشد
        bot.reply_to(message, "لطفاً فقط یک عدد بین ۱ تا ۱۰۰ وارد کنید! 🙂")

# ------------------- هندلر پیش‌فرض -------------------
@bot.message_handler(func=lambda m: True)
def fallback(message):
    user_id = message.from_user.id
    text = message.text.strip()
    
    # اگر کاربر در حال بازی حدس عدد هست
    if user_id in user_data and 'target' in user_data[user_id]:
        return  # هندلر جداگانه داره، اینجا کاری نکن
    
    # اگر کاربر در حال تکمیل پروفایل هست
    if user_id in PROFILE_FLOW:
        return  # هندلر جداگانه داره، اینجا کاری نکن
    
    # اگر کاربر در حال ثبت سفارش هست
    if user_id in ORDER_FLOW:
        return  # هندلر جداگانه داره، اینجا کاری نکن
    
    # برای سایر پیام‌های متنی
    if text in ["🧑🏻 پروفایل", "📦 محصولات", "🛒 سبد خرید", "❤️ علاقه‌مندی‌ها", 
               "📋 تاریخچه سفارشات", "🎮 سرگرمی", "🎫 درباره ما", "🏠 منوی اصلی", 
               "📞 پشتیبانی", "📖 راهنما", "🔙 بازگشت", "📦 ادامه خرید"]:
        return  # این پیام‌ها توسط هندلر اصلی handle_text_messages پردازش میشن
    
    # اگر هیچکدام از حالت‌های بالا نبود، منوی اصلی رو نمایش بده
    send_main_menu(message.chat.id)

# ------------------- دستور /profile -------------------
@bot.message_handler(commands=['profile'])
def profile_cmd(message):
    chat_id = message.chat.id
    if chat_id not in USER_PROFILES:
        bot.reply_to(message, "برای شروع از /start استفاده کن.")
        return
    send_user_profile(chat_id)
    send_main_menu(chat_id)

#--------------------اجرا----------------------
if __name__ == "__main__":
    logger.info("ربات در حال راه اندازی است...")
    try:
        bot.infinity_polling(skip_pending=True, timeout=30, long_polling_timeout=25)
    except Exception as e:
        logger.error(f"خطا در اجرای ربات: {e}")