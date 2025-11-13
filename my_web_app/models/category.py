import json
import uuid
import os
from datetime import datetime
from typing import List, Dict, Optional, Any
from dataclasses import dataclass

@dataclass
class Category:
    """کلاس مدل دسته‌بندی لباس زنانه"""
    id: str
    name: str
    slug: str
    description: str
    icon: str
    image: str
    color: str
    parent_id: Optional[str]
    level: int
    sort_order: int
    is_active: bool
    is_featured: bool
    is_trending: bool
    product_count: int
    filters: Optional[Dict[str, List[str]]]
    specifications: Optional[List[str]]
    size_guide: Optional[Dict[str, str]]
    created_at: str
    updated_at: str
    children: List['Category'] = None

    def __post_init__(self):
        if self.children is None:
            self.children = []

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Category':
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
    """مدیریت دسته‌بندی‌های لباس زنانه"""
    
    def __init__(self):
        current_dir = os.path.dirname(os.path.abspath(__file__))
        self.data_file = os.path.join(current_dir, '..', 'assets', 'data', 'categories.json')
        self.categories: List[Category] = []
        self.categories_dict: Dict[str, Category] = {}
        self.load_categories()
    
    def load_categories(self):
        try:
            with open(self.data_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
                self._parse_categories(data.get('categories', {}))
        except FileNotFoundError:
            self._create_women_fashion_categories()
    
    def _parse_categories(self, categories_data: Dict[str, Any]):
        def parse_recursive(data: Dict[str, Any], level: int = 0, parent_id: str = None):
            for key, cat_data in data.items():
                cat_data['level'] = level
                cat_data['parent_id'] = parent_id
                
                category = Category.from_dict(cat_data)
                self.categories.append(category)
                self.categories_dict[category.id] = category
                self.categories_dict[category.slug] = category
                
                if 'children' in cat_data and cat_data['children']:
                    parse_recursive(cat_data['children'], level + 1, category.id)
        
        parse_recursive(categories_data)
    
    def _create_women_fashion_categories(self):
        """ایجاد کاتالوگ لباس زنانه"""
        women_fashion_data = {
            "categories": {
                "dresses": {
                    "id": str(uuid.uuid4()),
                    "name": "پیراهن و لباس",
                    "slug": "dresses",
                    "description": "مجموعه کامل پیراهن‌های زنانه شیک و مدرن",
                    "icon": "👗",
                    "color": "#E91E63",
                    "sort_order": 1,
                    "is_active": True,
                    "is_featured": True,
                    "is_trending": True,
                    "product_count": 145,
                    "filters": {
                        "size": ["XS", "S", "M", "L", "XL", "XXL"],
                        "color": ["مشکی", "سفید", "قرمز", "آبی", "صورتی", "سبز", "زرد", "بنفش", "کرم"],
                        "style": ["کژوال", "مجلسی", "اسپرت", "کاری", "مهمانی", "عروسی"],
                        "sleeve": ["بدون آستین", "آستین کوتاه", "آستین بلند", "آستین سه‌ربع"],
                        "length": ["کوتاه", "زانو", "میدی", "بلند", "مینی"],
                        "occasion": ["روزمره", "اداری", "مهمانی", "عروسی", "تابستانی", "زمستانی"],
                        "material": ["پنبه", "ابریشم", "شیفون", "ژرسی", "کتان", "ویسکوز"]
                    },
                    "size_guide": {
                        "XS": "سینه: 78-82 سم، کمر: 58-62 سم، باسن: 86-90 سم",
                        "S": "سینه: 82-86 سم، کمر: 62-66 سم، باسن: 90-94 سم",
                        "M": "سینه: 86-90 سم، کمر: 66-70 سم، باسن: 94-98 سم",
                        "L": "سینه: 90-94 سم، کمر: 70-74 سم، باسن: 98-102 سم",
                        "XL": "سینه: 94-98 سم، کمر: 74-78 سم، باسن: 102-106 سم"
                    },
                    "children": {}
                },
                "tops_blouses": {
                    "id": str(uuid.uuid4()),
                    "name": "تاپ و بلوز",
                    "slug": "tops-blouses",
                    "description": "انواع تاپ، بلوز و پیراهن کوتاه زنانه",
                    "icon": "👚",
                    "color": "#FF4081",
                    "sort_order": 2,
                    "is_active": True,
                    "is_featured": True,
                    "is_trending": False,
                    "product_count": 98,
                    "filters": {
                        "size": ["XS", "S", "M", "L", "XL", "XXL"],
                        "color": ["مشکی", "سفید", "آبی", "قرمز", "صورتی", "کرم", "خاکستری"],
                        "style": ["کژوال", "اداری", "اسپرت", "شیک", "بوهو"],
                        "neckline": ["یقه گرد", "یقه وی", "یقه پیراهنی", "یقه قایقی", "یقه هفت"],
                        "sleeve": ["بدون آستین", "آستین کوتاه", "آستین بلند", "آستین سه‌ربع"],
                        "material": ["پنبه", "ابریشم", "ویسکوز", "پلی‌استر", "مخلوط", "کتان"],
                        "fit": ["اسلیم فیت", "ریلکس فیت", "آور سایز"]
                    },
                    "children": {}
                },
                "pants_jeans": {
                    "id": str(uuid.uuid4()),
                    "name": "شلوار و جین",
                    "slug": "pants-jeans",
                    "description": "مجموعه کامل شلوار، جین و لگ زنانه",
                    "icon": "👖",
                    "color": "#2196F3",
                    "sort_order": 3,
                    "is_active": True,
                    "is_featured": True,
                    "is_trending": True,
                    "product_count": 87,
                    "filters": {
                        "size": ["24", "26", "28", "30", "32", "34", "36", "38", "40"],
                        "color": ["آبی", "مشکی", "سفید", "خاکستری", "کرم", "قهوه‌ای"],
                        "style": ["جین کلاسیک", "جین اسکینی", "شلوار پارچه‌ای", "لگ", "شلوار گشاد", "شلوار راسته"],
                        "fit": ["اسلیم فیت", "ریلکس فیت", "استرایت فیت", "بوت کات", "وایدلگ"],
                        "rise": ["کمر پایین", "کمر متوسط", "کمر بالا"],
                        "length": ["کراپ", "معمولی", "بلند"],
                        "material": ["دنیم", "پنبه", "پلی‌استر", "الاستن", "کتان"]
                    },
                    "children": {}
                },
                "skirts": {
                    "id": str(uuid.uuid4()),
                    "name": "دامن",
                    "slug": "skirts",
                    "description": "انواع دامن کوتاه، بلند و میدی شیک",
                    "icon": "🩱",
                    "color": "#9C27B0",
                    "sort_order": 4,
                    "is_active": True,
                    "is_featured": False,
                    "is_trending": False,
                    "product_count": 54,
                    "filters": {
                        "size": ["XS", "S", "M", "L", "XL", "XXL"],
                        "length": ["مینی", "زانو", "میدی", "بلند", "مکسی"],
                        "style": ["A-line", "پلیسه", "مداد", "گشاد", "راسته", "آسمتریک"],
                        "color": ["مشکی", "سفید", "قرمز", "آبی", "کرم", "قهوه‌ای", "خاکستری"],
                        "material": ["پنبه", "ابریشم", "شیفون", "دنیم", "چرم", "ژرسی"],
                        "occasion": ["کژوال", "اداری", "مجلسی", "روزمره"]
                    },
                    "children": {}
                },
                "outerwear": {
                    "id": str(uuid.uuid4()),
                    "name": "کت و کاپشن",
                    "slug": "outerwear",
                    "description": "انواع کت، کاردیگان، کاپشن و ژاکت زنانه",
                    "icon": "🧥",
                    "color": "#795548",
                    "sort_order": 5,
                    "is_active": True,
                    "is_featured": True,
                    "is_trending": False,
                    "product_count": 76,
                    "filters": {
                        "size": ["XS", "S", "M", "L", "XL", "XXL"],
                        "type": ["کت کلاسیک", "کاردیگان", "کاپشن", "ژاکت", "پالتو", "هودی", "بلیزر"],
                        "color": ["مشکی", "خاکستری", "کرم", "قهوه‌ای", "آبی", "سفید"],
                        "season": ["بهاره", "پاییزه", "زمستانی", "چهارفصل"],
                        "material": ["پشم", "پنبه", "کشمیر", "پلی‌استر", "نایلون", "مخلوط"],
                        "length": ["کوتاه", "متوسط", "بلند"],
                        "style": ["کلاسیک", "مدرن", "اسپرت", "بوهو"]
                    },
                    "children": {}
                },
                "accessories": {
                    "id": str(uuid.uuid4()),
                    "name": "اکسسوری",
                    "slug": "accessories",
                    "description": "کیف، کفش، جواهرات و اکسسوری زنانه",
                    "icon": "👜",
                    "color": "#FF9800",
                    "sort_order": 6,
                    "is_active": True,
                    "is_featured": True,
                    "is_trending": True,
                    "product_count": 132,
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
                            "product_count": 45,
                            "filters": {
                                "type": ["کیف دستی", "کوله پشتی", "کیف مسافرتی", "کلاچ", "توته بگ"],
                                "color": ["مشکی", "قهوه‌ای", "کرم", "سفید", "قرمز", "آبی"],
                                "material": ["چرم طبیعی", "چرم مصنوعی", "پارچه", "کنف"],
                                "size": ["کوچک", "متوسط", "بزرگ"],
                                "occasion": ["روزمره", "اداری", "مهمانی", "ورزشی", "مسافرت"]
                            },
                            "children": {}
                        },
                        "shoes": {
                            "id": str(uuid.uuid4()),
                            "name": "کفش",
                            "slug": "shoes",
                            "description": "انواع کفش زنانه شیک و راحت",
                            "icon": "👠",
                            "color": "#5D4037",
                            "sort_order": 2,
                            "is_active": True,
                            "is_featured": True,
                            "product_count": 67,
                            "filters": {
                                "type": ["پاشنه بلند", "کفش تخت", "نیم بوت", "بوت", "کتونی", "صندل"],
                                "size": ["36", "37", "38", "39", "40", "41", "42"],
                                "color": ["مشکی", "قهوه‌ای", "سفید", "کرم", "آبی", "قرمز"],
                                "material": ["چرم طبیعی", "چرم مصنوعی", "ورنی", "سوئد", "پارچه"],
                                "heel_height": ["تخت", "پاشنه کم", "پاشنه متوسط", "پاشنه بلند"],
                                "occasion": ["کژوال", "اداری", "مجلسی", "ورزشی"]
                            },
                            "children": {}
                        },
                        "jewelry": {
                            "id": str(uuid.uuid4()),
                            "name": "جواهرات",
                            "slug": "jewelry",
                            "description": "انواع جواهرات و زیورآلات زنانه",
                            "icon": "💍",
                            "color": "#FFD700",
                            "sort_order": 3,
                            "is_active": True,
                            "is_featured": False,
                            "product_count": 20,
                            "filters": {
                                "type": ["گردنبند", "دستبند", "انگشتر", "گوشواره", "سرویس"],
                                "material": ["طلا", "نقره", "استیل", "مهره", "سنگ طبیعی"],
                                "style": ["کلاسیک", "مدرن", "بوهو", "مینیمال"]
                            },
                            "children": {}
                        }
                    }
                },
                "lingerie": {
                    "id": str(uuid.uuid4()),
                    "name": "لباس زیر",
                    "slug": "lingerie",
                    "description": "مجموعه لباس زیر زنانه با کیفیت",
                    "icon": "🩲",
                    "color": "#F8BBD9",
                    "sort_order": 7,
                    "is_active": True,
                    "is_featured": False,
                    "is_trending": False,
                    "product_count": 43,
                    "filters": {
                        "type": ["ست لباس زیر", "سوتین", "شورت", "لباس خواب"],
                        "size": ["XS", "S", "M", "L", "XL", "XXL"],
                        "color": ["مشکی", "سفید", "کرم", "صورتی", "قرمز", "آبی"],
                        "material": ["پنبه", "مودال", "لیکرا", "ابریشم", "مخلوط"]
                    },
                    "children": {}
                }
            }
        }
        
        os.makedirs(os.path.dirname(self.data_file), exist_ok=True)
        with open(self.data_file, 'w', encoding='utf-8') as f:
            json.dump(women_fashion_data, f, ensure_ascii=False, indent=2)
        
        self._parse_categories(women_fashion_data['categories'])
    
    def get_all_categories(self, active_only: bool = True) -> List[Category]:
        if active_only:
            return [cat for cat in self.categories if cat.is_active]
        return self.categories
    
    def get_root_categories(self) -> List[Category]:
        root_cats = [cat for cat in self.categories if cat.level == 0 and cat.is_active]
        return sorted(root_cats, key=lambda x: x.sort_order)
    
    def get_featured_categories(self) -> List[Category]:
        featured = [cat for cat in self.categories if cat.is_featured and cat.is_active]
        return sorted(featured, key=lambda x: x.sort_order)[:8]
    
    def get_trending_categories(self) -> List[Category]:
        trending = [cat for cat in self.categories if cat.is_trending and cat.is_active]
        return sorted(trending, key=lambda x: x.sort_order)[:6]
    
    def get_category_by_slug(self, slug: str) -> Optional[Category]:
        return self.categories_dict.get(slug)
    
    def get_children_categories(self, parent_slug: str) -> List[Category]:
        parent = self.get_category_by_slug(parent_slug)
        if not parent:
            return []
        
        children = [cat for cat in self.categories 
                   if cat.parent_id == parent.id and cat.is_active]
        return sorted(children, key=lambda x: x.sort_order)
    
    def search_categories(self, query: str) -> List[Category]:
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

