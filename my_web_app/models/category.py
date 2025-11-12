import json
import uuid
import os
from datetime import datetime
from typing import List, Dict, Optional, Any
from dataclasses import dataclass

@dataclass
class Category:
    """کلاس مدل دسته‌بندی لباس"""
    id: str
    name: str
    slug: str
    description: str
    icon: str
    image: str
    color: str  # رنگ مخصوص هر دسته
    parent_id: Optional[str]
    level: int
    sort_order: int
    is_active: bool
    is_featured: bool
    is_trending: bool  # ترند بودن
    product_count: int
    filters: Optional[Dict[str, List[str]]]
    specifications: Optional[List[str]]
    size_guide: Optional[Dict[str, str]]  # راهنمای سایز
    created_at: str
    updated_at: str
    children: List['Category'] = None

    def __post_init__(self):
        if self.children is None:
            self.children = []

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Category':
        """ایجاد Category از دیکشنری"""
        return cls(
            id=data.get('id', str(uuid.uuid4())),
            name=data.get('name', ''),
            slug=data.get('slug', ''),
            description=data.get('description', ''),
            icon=data.get('icon', '👗'),
            image=data.get('image', ''),
            color=data.get('color', '#E91E63'),
            parent_id=data.get('parent_id'),
            level=data.get('level', 0),
            sort_order=data.get('sort_order', 0),
            is_active=data.get('is_active', True),
            is_featured=data.get('is_featured', False),
            is_trending=data.get('is_trending', False),
            product_count=data.get('product_count', 0),
            filters=data.get('filters'),
            specifications=data.get('specifications'),
            size_guide=data.get('size_guide'),
            created_at=data.get('created_at', datetime.now().isoformat()),
            updated_at=data.get('updated_at', datetime.now().isoformat()),
        )

class CategoryManager:
    """مدیریت دسته‌بندی‌های فروشگاه لباس"""
    
    def __init__(self):
        # تشخیص مسیر فایل JSON
        current_dir = os.path.dirname(os.path.abspath(__file__))
        self.data_file = os.path.join(current_dir, '..', 'assets', 'data', 'categories.json')
        
        self.categories: List[Category] = []
        self.categories_dict: Dict[str, Category] = {}
        self.load_categories()
    
    def load_categories(self):
        """بارگذاری دسته‌ها"""
        try:
            with open(self.data_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
                self._parse_categories(data.get('categories', {}))
        except FileNotFoundError:
            print("فایل categories.json یافت نشد، در حال ایجاد کاتالوگ فروشگاه لباس...")
            self._create_fashion_categories()
    
    def _parse_categories(self, categories_data: Dict[str, Any]):
        """پارس کردن داده‌های دسته‌ها"""
        def parse_recursive(data: Dict[str, Any], level: int = 0, parent_id: str = None):
            for key, cat_data in data.items():
                cat_data['level'] = level
                cat_data['parent_id'] = parent_id
                
                category = Category.from_dict(cat_data)
                self.categories.append(category)
                self.categories_dict[category.id] = category
                self.categories_dict[category.slug] = category
                
                # پردازش فرزندان
                if 'children' in cat_data and cat_data['children']:
                    parse_recursive(cat_data['children'], level + 1, category.id)
        
        parse_recursive(categories_data)
    
    def _create_fashion_categories(self):
        """ایجاد کاتالوگ فروشگاه لباس"""
        fashion_data = {
            "categories": {
                "womens_fashion": {
                    "id": str(uuid.uuid4()),
                    "name": "پوشاک زنانه",
                    "slug": "womens-fashion",
                    "description": "مجموعه کامل پوشاک زنانه مدرن و شیک",
                    "icon": "👚",
                    "color": "#E91E63",
                    "sort_order": 1,
                    "is_active": True,
                    "is_featured": True,
                    "is_trending": True,
                    "product_count": 450,
                    "created_at": datetime.now().isoformat(),
                    "updated_at": datetime.now().isoformat(),
                    "children": {
                        "dresses": {
                            "id": str(uuid.uuid4()),
                            "name": "پیراهن و لباس مجلسی",
                            "slug": "dresses",
                            "description": "انواع پیراهن کژوال، مجلسی و روزمره",
                            "icon": "👗",
                            "color": "#FF4081",
                            "sort_order": 1,
                            "is_active": True,
                            "is_featured": True,
                            "is_trending": True,
                            "product_count": 120,
                            "filters": {
                                "size": ["XS", "S", "M", "L", "XL", "XXL"],
                                "color": ["مشکی", "سفید", "قرمز", "آبی", "صورتی", "سبز", "زرد", "بنفش"],
                                "style": ["کژوال", "مجلسی", "اسپرت", "کاری", "مهمانی"],
                                "sleeve": ["بدون آستین", "آستین کوتاه", "آستین بلند", "آستین سه‌ربع"],
                                "length": ["کوتاه", "زانو", "میدی", "بلند"],
                                "occasion": ["روزمره", "اداری", "مهمانی", "عروسی", "تابستانی"]
                            },
                            "size_guide": {
                                "XS": "سینه: 78-82 سم، کمر: 58-62 سم",
                                "S": "سینه: 82-86 سم، کمر: 62-66 سم",
                                "M": "سینه: 86-90 سم، کمر: 66-70 سم",
                                "L": "سینه: 90-94 سم، کمر: 70-74 سم"
                            },
                            "children": {}
                        },
                        "tops": {
                            "id": str(uuid.uuid4()),
                            "name": "تاپ و بلوز",
                            "slug": "tops-blouses",
                            "description": "انواع تاپ، بلوز و پیراهن زنانه",
                            "icon": "👕",
                            "color": "#FF6B9D",
                            "sort_order": 2,
                            "is_active": True,
                            "is_featured": True,
                            "product_count": 95,
                            "filters": {
                                "size": ["XS", "S", "M", "L", "XL", "XXL"],
                                "color": ["مشکی", "سفید", "آبی", "قرمز", "صورتی", "کرم"],
                                "style": ["کژوال", "اداری", "اسپرت", "شیک"],
                                "neckline": ["یقه گرد", "یقه وی", "یقه پیراهنی", "یقه قایقی"],
                                "material": ["پنبه", "ابریشم", "ویسکوز", "پلی‌استر", "مخلوط"]
                            },
                            "children": {}
                        },
                        "pants": {
                            "id": str(uuid.uuid4()),
                            "name": "شلوار و جین",
                            "slug": "pants-jeans",
                            "description": "انواع شلوار، جین و لگ زنانه",
                            "icon": "👖",
                            "color": "#4A90E2",
                            "sort_order": 3,
                            "is_active": True,
                            "is_featured": True,
                            "product_count": 85,
                            "filters": {
                                "size": ["24", "26", "28", "30", "32", "34", "36", "38"],
                                "color": ["آبی", "مشکی", "سفید", "خاکستری", "کرم"],
                                "style": ["جین کلاسیک", "جین اسکینی", "شلوار پارچه‌ای", "لگ", "شلوار گشاد"],
                                "fit": ["اسلیم فیت", "ریلکس فیت", "استرایت فیت", "بوت کات"],
                                "rise": ["کمر پایین", "کمر متوسط", "کمر بالا"]
                            },
                            "children": {}
                        },
                        "skirts": {
                            "id": str(uuid.uuid4()),
                            "name": "دامن",
                            "slug": "skirts",
                            "description": "انواع دامن کوتاه، بلند و میدی",
                            "icon": "👚",
                            "color": "#9C27B0",
                            "sort_order": 4,
                            "is_active": True,
                            "is_featured": False,
                            "product_count": 65,
                            "filters": {
                                "size": ["XS", "S", "M", "L", "XL"],
                                "length": ["مینی", "زانو", "میدی", "بلند"],
                                "style": ["A-line", "پلیسه", "مداد", "گشاد"],
                                "color": ["مشکی", "سفید", "قرمز", "آبی", "کرم"]
                            },
                            "children": {}
                        },
                        "outerwear": {
                            "id": str(uuid.uuid4()),
                            "name": "کت و کاپشن",
                            "slug": "outerwear",
                            "description": "انواع کت، کاردیگان، کاپشن و ژاکت",
                            "icon": "🧥",
                            "color": "#795548",
                            "sort_order": 5,
                            "is_active": True,
                            "is_featured": True,
                            "product_count": 75,
                            "filters": {
                                "size": ["XS", "S", "M", "L", "XL"],
                                "type": ["کت", "کاردیگان", "کاپشن", "ژاکت", "پالتو"],
                                "color": ["مشکی", "خاکستری", "کرم", "قهوه‌ای", "آبی"],
                                "season": ["بهاره", "پاییزه", "زمستانی", "چهارفصل"]
                            },
                            "children": {}
                        }
                    }
                },
                "mens_fashion": {
                    "id": str(uuid.uuid4()),
                    "name": "پوشاک مردانه",
                    "slug": "mens-fashion",
                    "description": "مجموعه کامل پوشاک مردانه کلاسیک و مدرن",
                    "icon": "👔",
                    "color": "#2196F3",
                    "sort_order": 2,
                    "is_active": True,
                    "is_featured": True,
                    "is_trending": False,
                    "product_count": 380,
                    "created_at": datetime.now().isoformat(),
                    "updated_at": datetime.now().isoformat(),
                    "children": {
                        "shirts": {
                            "id": str(uuid.uuid4()),
                            "name": "پیراهن مردانه",
                            "slug": "mens-shirts",
                            "description": "انواع پیراهن کلاسیک، کژوال و اداری",
                            "icon": "👕",
                            "color": "#1976D2",
                            "sort_order": 1,
                            "is_active": True,
                            "is_featured": True,
                            "product_count": 95,
                            "filters": {
                                "size": ["S", "M", "L", "XL", "XXL", "3XL"],
                                "color": ["سفید", "آبی", "مشکی", "خاکستری", "کرم"],
                                "style": ["کلاسیک", "کژوال", "اسپرت", "اداری"],
                                "sleeve": ["آستین بلند", "آستین کوتاه"],
                                "collar": ["یقه معمولی", "یقه ماو", "یقه پیراهنی"],
                                "pattern": ["ساده", "راه‌راه", "چهارخانه", "نقطه‌ای"]
                            },
                            "children": {}
                        },
                        "pants": {
                            "id": str(uuid.uuid4()),
                            "name": "شلوار مردانه",
                            "slug": "mens-pants",
                            "description": "انواع شلوار پارچه‌ای، جین و اسپرت",
                            "icon": "👖",
                            "color": "#0D47A1",
                            "sort_order": 2,
                            "is_active": True,
                            "is_featured": True,
                            "product_count": 85,
                            "filters": {
                                "size": ["28", "30", "32", "34", "36", "38", "40", "42"],
                                "color": ["آبی", "مشکی", "خاکستری", "کرم", "قهوه‌ای"],
                                "style": ["جین", "پارچه‌ای", "اسپرت", "کتان"],
                                "fit": ["اسلیم فیت", "ریگولار فیت", "کلاسیک فیت"]
                            },
                            "children": {}
                        },
                        "suits": {
                            "id": str(uuid.uuid4()),
                            "name": "کت و شلوار",
                            "slug": "suits",
                            "description": "انواع کت و شلوار اداری و مجلسی",
                            "icon": "🤵",
                            "color": "#37474F",
                            "sort_order": 3,
                            "is_active": True,
                            "is_featured": True,
                            "product_count": 45,
                            "filters": {
                                "size": ["44", "46", "48", "50", "52", "54"],
                                "color": ["مشکی", "خاکستری تیره", "آبی سرمه‌ای", "کرم"],
                                "style": ["کلاسیک", "اسلیم فیت", "مدرن"],
                                "occasion": ["اداری", "مجلسی", "عروسی"]
                            },
                            "children": {}
                        },
                        "tshirts": {
                            "id": str(uuid.uuid4()),
                            "name": "تی‌شرت و پولو",
                            "slug": "tshirts-polo",
                            "description": "انواع تی‌شرت، پولو و هودی مردانه",
                            "icon": "👕",
                            "color": "#FF5722",
                            "sort_order": 4,
                            "is_active": True,
                            "is_featured": False,
                            "product_count": 110,
                            "filters": {
                                "size": ["S", "M", "L", "XL", "XXL"],
                                "color": ["سفید", "مشکی", "آبی", "قرمز", "خاکستری"],
                                "style": ["تی‌شرت ساده", "پولو", "هودی", "تانک تاپ"],
                                "material": ["پنبه", "پلی‌استر", "مخلوط"]
                            },
                            "children": {}
                        }
                    }
                },
                "accessories": {
                    "id": str(uuid.uuid4()),
                    "name": "اکسسوری و کیف",
                    "slug": "accessories",
                    "description": "انواع کیف، کفش، جواهرات و اکسسوری",
                    "icon": "👜",
                    "color": "#FF9800",
                    "sort_order": 3,
                    "is_active": True,
                    "is_featured": True,
                    "is_trending": True,
                    "product_count": 280,
                    "created_at": datetime.now().isoformat(),
                    "updated_at": datetime.now().isoformat(),
                    "children": {
                        "bags": {
                            "id": str(uuid.uuid4()),
                            "name": "کیف و کوله",
                            "slug": "bags",
                            "description": "انواع کیف دستی، کوله پشتی و کیف مسافرتی",
                            "icon": "👝",
                            "color": "#F57C00",
                            "sort_order": 1,
                            "is_active": True,
                            "is_featured": True,
                            "product_count": 85,
                            "filters": {
                                "type": ["کیف دستی", "کوله پشتی", "کیف مسافرتی", "کیف لپ تاپ"],
                                "color": ["مشکی", "قهوه‌ای", "کرم", "سفید", "قرمز"],
                                "material": ["چرم طبیعی", "چرم مصنوعی", "پارچه", "کیش"],
                                "brand": ["ایرانی", "ترک", "چینی"],
                                "size": ["کوچک", "متوسط", "بزرگ"]
                            },
                            "children": {}
                        },
                        "shoes": {
                            "id": str(uuid.uuid4()),
                            "name": "کفش",
                            "slug": "shoes",
                            "description": "انواع کفش مردانه، زنانه و ورزشی",
                            "icon": "👠",
                            "color": "#5D4037",
                            "sort_order": 2,
                            "is_active": True,
                            "is_featured": True,
                            "product_count": 120,
                            "filters": {
                                "gender": ["زنانه", "مردانه", "یونیسکس"],
                                "type": ["کلاسیک", "اسپرت", "کژوال", "رسمی", "پاشنه بلند"],
                                "size": ["36", "37", "38", "39", "40", "41", "42", "43", "44", "45"],
                                "color": ["مشکی", "قهوه‌ای", "سفید", "کرم", "آبی"],
                                "material": ["چرم", "پارچه", "ورنی", "سوئد"]
                            },
                            "children": {}
                        },
                        "jewelry": {
                            "id": str(uuid.uuid4()),
                            "name": "جواهرات و ساعت",
                            "slug": "jewelry-watches",
                            "description": "انواع جواهرات، ساعت و زیورآلات",
                            "icon": "💍",
                            "color": "#FFD700",
                            "sort_order": 3,
                            "is_active": True,
                            "is_featured": False,
                            "product_count": 75,
                            "filters": {
                                "type": ["گردنبند", "دستبند", "انگشتر", "ساعت", "گوشواره"],
                                "material": ["طلا", "نقره", "استیل", "چرم", "پلاستیک"],
                                "gender": ["زنانه", "مردانه", "یونیسکس"],
                                "brand": ["ایرانی", "خارجی"]
                            },
                            "children": {}
                        }
                    }
                },
                "sports": {
                    "id": str(uuid.uuid4()),
                    "name": "پوشاک ورزشی",
                    "slug": "sportswear",
                    "description": "انواع لباس ورزشی، کفش ورزشی و تجهیزات",
                    "icon": "⚽",
                    "color": "#4CAF50",
                    "sort_order": 4,
                    "is_active": True,
                    "is_featured": False,
                    "is_trending": True,
                    "product_count": 190,
                    "created_at": datetime.now().isoformat(),
                    "updated_at": datetime.now().isoformat(),
                    "children": {
                        "activewear": {
                            "id": str(uuid.uuid4()),
                            "name": "لباس ورزشی",
                            "slug": "activewear",
                            "description": "انواع لباس ورزشی و فیتنس",
                            "icon": "🏃",
                            "color": "#388E3C",
                            "sort_order": 1,
                            "is_active": True,
                            "is_featured": True,
                            "product_count": 95,
                            "filters": {
                                "gender": ["مردانه", "زنانه", "یونیسکس"],
                                "sport": ["فیتنس", "یوگا", "دویدن", "بدنسازی", "تنیس"],
                                "type": ["ست ورزشی", "شورت", "لگ ورزشی", "تاپ ورزشی"],
                                "size": ["S", "M", "L", "XL", "XXL"],
                                "color": ["مشکی", "خاکستری", "آبی", "قرمز", "سفید"]
                            },
                            "children": {}
                        },
                        "sneakers": {
                            "id": str(uuid.uuid4()),
                            "name": "کفش ورزشی",
                            "slug": "sneakers",
                            "description": "انواع کفش ورزشی و کتونی",
                            "icon": "👟",
                            "color": "#1B5E20",
                            "sort_order": 2,
                            "is_active": True,
                            "is_featured": True,
                            "product_count": 95,
                            "filters": {
                                "gender": ["مردانه", "زنانه", "یونیسکس"],
                                "brand": ["نایک", "آدیداس", "پوما", "ریباک", "ایرانی"],
                                "sport": ["دویدن", "بسکتبال", "فوتبال", "تنیس", "فیتنس"],
                                "size": ["36", "37", "38", "39", "40", "41", "42", "43", "44", "45"],
                                "color": ["سفید", "مشکی", "آبی", "قرمز", "خاکستری"]
                            },
                            "children": {}
                        }
                    }
                },
                "kids_fashion": {
                    "id": str(uuid.uuid4()),
                    "name": "پوشاک بچگانه",
                    "slug": "kids-fashion",
                    "description": "مجموعه کامل پوشاک نوزاد، کودک و نوجوان",
                    "icon": "👶",
                    "color": "#FF5722",
                    "sort_order": 5,
                    "is_active": True,
                    "is_featured": True,
                    "is_trending": False,
                    "product_count": 220,
                    "created_at": datetime.now().isoformat(),
                    "updated_at": datetime.now().isoformat(),
                    "children": {
                        "baby": {
                            "id": str(uuid.uuid4()),
                            "name": "پوشاک نوزاد",
                            "slug": "baby-clothes",
                            "description": "لباس نوزاد 0 تا 24 ماه",
                            "icon": "🍼",
                            "color": "#FFB74D",
                            "sort_order": 1,
                            "is_active": True,
                            "is_featured": True,
                            "product_count": 85,
                            "filters": {
                                "age": ["0-3 ماه", "3-6 ماه", "6-12 ماه", "12-18 ماه", "18-24 ماه"],
                                "gender": ["پسرانه", "دخترانه", "یونیسکس"],
                                "type": ["سرهمی", "بادی", "پیراهن", "شلوار"],
                                "material": ["پنبه ارگانیک", "پنبه معمولی", "نخ"]
                            },
                            "children": {}
                        },
                        "girls": {
                            "id": str(uuid.uuid4()),
                            "name": "پوشاک دخترانه",
                            "slug": "girls-clothes",
                            "description": "لباس دختران 2 تا 14 سال",
                            "icon": "👧",
                            "color": "#E91E63",
                            "sort_order": 2,
                            "is_active": True,
                            "is_featured": True,
                            "product_count": 75,
                            "filters": {
                                "age": ["2-4 سال", "4-6 سال", "6-8 سال", "8-10 سال", "10-12 سال", "12-14 سال"],
                                "type": ["پیراهن", "تاپ", "شلوار", "دامن", "ست"],
                                "color": ["صورتی", "بنفش", "آبی", "سفید", "قرمز"],
                                "style": ["کژوال", "مجلسی", "اسپرت"]
                            },
                            "children": {}
                        },
                        "boys": {
                            "id": str(uuid.uuid4()),
                            "name": "پوشاک پسرانه",
                            "slug": "boys-clothes",
                            "description": "لباس پسران 2 تا 14 سال",
                            "icon": "👦",
                            "color": "#2196F3",
                            "sort_order": 3,
                            "is_active": True,
                            "is_featured": True,
                            "product_count": 60,
                            "filters": {
                                "age": ["2-4 سال", "4-6 سال", "6-8 سال", "8-10 سال", "10-12 سال", "12-14 سال"],
                                "type": ["تی‌شرت", "پیراهن", "شلوار", "شورت", "ست"],
                                "color": ["آبی", "سبز", "قرمز", "خاکستری", "مشکی"],
                                "style": ["کژوال", "اسپرت", "اداری"]
                            },
                            "children": {}
                        }
                    }
                }
            }
        }
        
        # ایجاد پوشه اگر وجود نداشته باشد
        os.makedirs(os.path.dirname(self.data_file), exist_ok=True)
        
        # ذخیره کاتالوگ فروشگاه لباس
        with open(self.data_file, 'w', encoding='utf-8') as f:
            json.dump(fashion_data, f, ensure_ascii=False, indent=2)
        
        self._parse_categories(fashion_data['categories'])
    
    def get_all_categories(self, active_only: bool = True) -> List[Category]:
        """دریافت تمام دسته‌ها"""
        if active_only:
            return [cat for cat in self.categories if cat.is_active]
        return self.categories
    
    def get_root_categories(self) -> List[Category]:
        """دریافت دسته‌های ریشه"""
        root_cats = [cat for cat in self.categories if cat.level == 0 and cat.is_active]
        return sorted(root_cats, key=lambda x: x.sort_order)
    
    def get_featured_categories(self) -> List[Category]:
        """دریافت دسته‌های ویژه"""
        featured = [cat for cat in self.categories if cat.is_featured and cat.is_active]
        return sorted(featured, key=lambda x: x.sort_order)[:8]
    
    def get_trending_categories(self) -> List[Category]:
        """دریافت دسته‌های ترند"""
        trending = [cat for cat in self.categories if cat.is_trending and cat.is_active]
        return sorted(trending, key=lambda x: x.sort_order)[:6]
    
    def get_category_by_slug(self, slug: str) -> Optional[Category]:
        """دریافت دسته با slug"""
        return self.categories_dict.get(slug)
    
    def get_children_categories(self, parent_slug: str) -> List[Category]:
        """دریافت زیردسته‌ها"""
        parent = self.get_category_by_slug(parent_slug)
        if not parent:
            return []
        
        children = [cat for cat in self.categories 
                   if cat.parent_id == parent.id and cat.is_active]
        return sorted(children, key=lambda x: x.sort_order)
    
    def search_categories(self, query: str) -> List[Category]:
        """جستجو در دسته‌ها"""
        query = query.lower().strip()
        if not query:
            return []
        
        results = []
        for cat in self.categories:
            if (query in cat.name.lower() or 
                query in cat.description.lower()) and cat.is_active:
                results.append(cat)
        
        return results
    
    def get_breadcrumb(self, category_slug: str) -> List[Dict[str, str]]:
        """دریافت مسیر breadcrumb"""
        category = self.get_category_by_slug(category_slug)
        if not category:
            return []
        
        breadcrumb = []
        current = category
        
        while current:
            breadcrumb.insert(0, {
                'name': current.name,
                'slug': current.slug,
                'url': f'/catalog/{current.slug}'
            })
            
            if current.parent_id:
                current = self.categories_dict.get(current.parent_id)
            else:
                break
        
        return breadcrumb
