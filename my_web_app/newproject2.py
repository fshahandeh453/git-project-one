# models/product.py
import json
from datetime import datetime
from typing import List, Dict, Optional, Union
import uuid

class CategoryManager:
    """کلاس مدیریت دسته‌بندی محصولات با قابلیت‌های پیشرفته"""
    
    def __init__(self, data_file: str = "categories_data.json"):
        self.data_file = data_file
        self.categories = self._load_categories()
        
    def _load_categories(self) -> Dict:
        """بارگذاری دسته‌ها از فایل"""
        try:
            with open(self.data_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        except FileNotFoundError:
            return self._create_default_categories()
    
    def _create_default_categories(self) -> Dict:
        """ایجاد دسته‌بندی پیش‌فرض"""
        default_structure = {
            "categories": {
                "electronics": {
                    "id": str(uuid.uuid4()),
                    "name": "الکترونیک",
                    "slug": "electronics",
                    "description": "محصولات الکترونیکی و دیجیتال",
                    "icon": "🔌",
                    "image": "/assets/categories/electronics.jpg",
                    "parent_id": None,
                    "level": 0,
                    "sort_order": 1,
                    "is_active": True,
                    "is_featured": True,
                    "meta_title": "خرید محصولات الکترونیک",
                    "meta_description": "بهترین محصولات الکترونیک با قیمت مناسب",
                    "product_count": 0,
                    "created_at": datetime.now().isoformat(),
                    "updated_at": datetime.now().isoformat(),
                    "children": {
                        "smartphones": {
                            "id": str(uuid.uuid4()),
                            "name": "گوشی هوشمند",
                            "slug": "smartphones", 
                            "description": "انواع گوشی های هوشمند",
                            "icon": "📱",
                            "image": "/assets/categories/smartphones.jpg",
                            "parent_id": "electronics",
                            "level": 1,
                            "sort_order": 1,
                            "is_active": True,
                            "is_featured": True,
                            "specifications": ["برند", "حافظه", "رم", "دوربین"],
                            "filters": {
                                "brand": ["آیفون", "سامسونگ", "شیائومی", "هوآوی"],
                                "memory": ["32GB", "64GB", "128GB", "256GB", "512GB"],
                                "ram": ["3GB", "4GB", "6GB", "8GB", "12GB"]
                            },
                            "product_count": 0,
                            "children": {}
                        },
                        "laptops": {
                            "id": str(uuid.uuid4()),
                            "name": "لپ تاپ",
                            "slug": "laptops",
                            "description": "انواع لپ تاپ و نوت بوک",
                            "icon": "💻", 
                            "image": "/assets/categories/laptops.jpg",
                            "parent_id": "electronics",
                            "level": 1,
                            "sort_order": 2,
                            "is_active": True,
                            "is_featured": True,
                            "specifications": ["برند", "پردازنده", "رم", "حافظه", "کارت گرافیک"],
                            "filters": {
                                "brand": ["اپل", "ایسوس", "اچ پی", "دل", "لنوو"],
                                "processor": ["Intel Core i3", "Intel Core i5", "Intel Core i7", "AMD Ryzen"],
                                "ram": ["4GB", "8GB", "16GB", "32GB"]
                            },
                            "product_count": 0,
                            "children": {}
                        }
                    }
                },
                "fashion": {
                    "id": str(uuid.uuid4()),
                    "name": "پوشاک و مد",
                    "slug": "fashion",
                    "description": "انواع پوشاک، کفش و اکسسوری",
                    "icon": "👗",
                    "image": "/assets/categories/fashion.jpg", 
                    "parent_id": None,
                    "level": 0,
                    "sort_order": 2,
                    "is_active": True,
                    "is_featured": True,
                    "product_count": 0,
                    "created_at": datetime.now().isoformat(),
                    "updated_at": datetime.now().isoformat(),
                    "children": {
                        "mens_clothing": {
                            "id": str(uuid.uuid4()),
                            "name": "پوشاک مردانه",
                            "slug": "mens-clothing",
                            "description": "انواع پوشاک مردانه",
                            "icon": "👔",
                            "image": "/assets/categories/mens-clothing.jpg",
                            "parent_id": "fashion",
                            "level": 1,
                            "sort_order": 1,
                            "is_active": True,
                            "specifications": ["سایز", "جنس", "رنگ", "برند"],
                            "filters": {
                                "size": ["S", "M", "L", "XL", "XXL"],
                                "material": ["پنبه", "پشمی", "مخلوط", "ژان"],
                                "color": ["سفید", "مشکی", "آبی", "قرمز", "خاکستری"]
                            },
                            "product_count": 0,
                            "children": {}
                        },
                        "womens_clothing": {
                            "id": str(uuid.uuid4()),
                            "name": "پوشاک زنانه", 
                            "slug": "womens-clothing",
                            "description": "انواع پوشاک زنانه",
                            "icon": "👚",
                            "image": "/assets/categories/womens-clothing.jpg",
                            "parent_id": "fashion",
                            "level": 1,
                            "sort_order": 2,
                            "is_active": True,
                            "specifications": ["سایز", "جنس", "رنگ", "برند"],
                            "filters": {
                                "size": ["XS", "S", "M", "L", "XL"],
                                "material": ["پنبه", "ابریشم", "شیفون", "ژرسی"],
                                "style": ["کژوال", "مجلسی", "ورزشی", "کاری"]
                            },
                            "product_count": 0,
                            "children": {}
                        }
                    }
                },
                "home_garden": {
                    "id": str(uuid.uuid4()),
                    "name": "خانه و باغ",
                    "slug": "home-garden", 
                    "description": "لوازم خانگی، دکوراسیون و باغبانی",
                    "icon": "🏠",
                    "image": "/assets/categories/home-garden.jpg",
                    "parent_id": None,
                    "level": 0,
                    "sort_order": 3,
                    "is_active": True,
                    "is_featured": False,
                    "product_count": 0,
                    "created_at": datetime.now().isoformat(),
                    "updated_at": datetime.now().isoformat(),
                    "children": {
                        "furniture": {
                            "id": str(uuid.uuid4()),
                            "name": "مبلمان",
                            "slug": "furniture",
                            "description": "انواع مبل، میز و صندلی",
                            "icon": "🪑",
                            "image": "/assets/categories/furniture.jpg",
                            "parent_id": "home_garden",
                            "level": 1,
                            "sort_order": 1,
                            "is_active": True,
                            "specifications": ["جنس", "رنگ", "ابعاد", "سبک"],
                            "filters": {
                                "material": ["چوب", "فلز", "پلاستیک", "شیشه"],
                                "room": ["اتاق خواب", "پذیرایی", "ناهارخوری", "کودک"]
                            },
                            "product_count": 0,
                            "children": {}
                        }
                    }
                }
            },
            "settings": {
                "max_depth": 5,
                "default_sort": "sort_order",
                "cache_duration": 3600,
                "seo_enabled": True,
                "auto_slug": True
            }
        }
        
        # ذخیره داده‌های پیش‌فرض
        self._save_categories(default_structure)
        return default_structure
    
    def _save_categories(self, data: Dict) -> None:
        """ذخیره دسته‌ها در فایل"""
        with open(self.data_file, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
    
    def get_all_categories(self, active_only: bool = True) -> List[Dict]:
        """دریافت تمام دسته‌ها"""
        def extract_categories(cats_dict, result_list):
            for key, category in cats_dict.items():
                if not active_only or category.get('is_active', True):
                    result_list.append(category)
                if 'children' in category and category['children']:
                    extract_categories(category['children'], result_list)
        
        categories = []
        extract_categories(self.categories.get('categories', {}), categories)
        return sorted(categories, key=lambda x: x.get('sort_order', 999))
    
    def get_category_by_slug(self, slug: str) -> Optional[Dict]:
        """دریافت دسته براساس slug"""
        def find_category(cats_dict, target_slug):
            for key, category in cats_dict.items():
                if category.get('slug') == target_slug:
                    return category
                if 'children' in category:
                    result = find_category(category['children'], target_slug)
                    if result:
                        return result
            return None
        
        return find_category(self.categories.get('categories', {}), slug)
    
    def get_category_tree(self, parent_slug: Optional[str] = None) -> List[Dict]:
        """دریافت درخت دسته‌بندی"""
        if parent_slug:
            parent = self.get_category_by_slug(parent_slug)
            if parent and 'children' in parent:
                return list(parent['children'].values())
            return []
        
        # دسته‌های سطح اول
        root_categories = []
        for key, category in self.categories.get('categories', {}).items():
            if category.get('level', 0) == 0 and category.get('is_active', True):
                root_categories.append(category)
        
        return sorted(root_categories, key=lambda x: x.get('sort_order', 999))
    
    def get_breadcrumb(self, category_slug: str) -> List[Dict]:
        """دریافت breadcrumb برای دسته"""
        category = self.get_category_by_slug(category_slug)
        if not category:
            return []
        
        breadcrumb = []
        current = category
        
        while current:
            breadcrumb.insert(0, {
                'name': current['name'],
                'slug': current['slug'],
                'url': f"/catalog/{current['slug']}"
            })
            
            parent_id = current.get('parent_id')
            if parent_id:
                current = self.get_category_by_slug(parent_id)
            else:
                break
        
        return breadcrumb
    
    def get_featured_categories(self) -> List[Dict]:
        """دریافت دسته‌های ویژه"""
        featured = []
        for category in self.get_all_categories():
            if category.get('is_featured', False):
                featured.append(category)
        return featured[:6]  # محدود کردن به 6 دسته
    
    def search_categories(self, query: str) -> List[Dict]:
        """جستجو در دسته‌ها"""
        query = query.lower().strip()
        if not query:
            return []
        
        results = []
        for category in self.get_all_categories():
            name = category.get('name', '').lower()
            description = category.get('description', '').lower()
            
            if query in name or query in description:
                results.append(category)
        
        return results
    
    def get_category_filters(self, category_slug: str) -> Dict:
        """دریافت فیلترهای مخصوص هر دسته"""
        category = self.get_category_by_slug(category_slug)
        if category and 'filters' in category:
            return category['filters']
        return {}
    
    def update_product_count(self, category_slug: str, count: int) -> None:
        """به‌روزرسانی تعداد محصولات دسته"""
        def update_in_dict(cats_dict):
            for key, category in cats_dict.items():
                if category.get('slug') == category_slug:
                    category['product_count'] = count
                    category['updated_at'] = datetime.now().isoformat()
                    return True
                if 'children' in category:
                    if update_in_dict(category['children']):
                        return True
            return False
        
        if update_in_dict(self.categories.get('categories', {})):
            self._save_categories(self.categories)

# تست و نمونه استفاده
if __name__ == "__main__":
    # ایجاد نمونه مدیر دسته‌بندی
    category_manager = CategoryManager()
    
    print("🎯 سیستم دسته‌بندی محصولات راه‌اندازی شد!")
    print(f"📊 تعداد کل دسته‌ها: {len(category_manager.get_all_categories())}")
    
    # نمایش دسته‌های اصلی
    print("\n📂 دسته‌های اصلی:")
    for cat in category_manager.get_category_tree():
        print(f"  {cat['icon']} {cat['name']} ({cat['product_count']} محصول)")
    
    # نمایش دسته‌های ویژه
    print(f"\n⭐ دسته‌های ویژه:")
    for cat in category_manager.get_featured_categories():
        print(f"  {cat['icon']} {cat['name']}")
    
    # تست breadcrumb
    print(f"\n🗂️ مسیر دسته گوشی هوشمند:")
    breadcrumb = category_manager.get_breadcrumb('smartphones')
    breadcrumb_text = " → ".join([item['name'] for item in breadcrumb])
    print(f"  {breadcrumb_text}")
