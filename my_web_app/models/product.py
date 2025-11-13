import json
import uuid
import os
from datetime import datetime
from typing import List, Dict, Optional, Any
from dataclasses import dataclass
from enum import Enum

class ProductStatus(Enum):
    AVAILABLE = "موجود"
    OUT_OF_STOCK = "ناموجود"
    LIMITED = "محدود"
    PRE_ORDER = "پیش‌سفارش"

@dataclass
class ProductVariant:
    id: str
    color: str
    color_hex: str
    size: str
    sku: str
    price: float
    stock_quantity: int
    images: List[str]
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'ProductVariant':
        return cls(
            id=data.get('id', str(uuid.uuid4())),
            color=data.get('color', ''),
            color_hex=data.get('color_hex', '#000000'),
            size=data.get('size', ''),
            sku=data.get('sku', ''),
            price=data.get('price', 0.0),
            stock_quantity=data.get('stock_quantity', 0),
            images=data.get('images', []),
        )

@dataclass
class ProductReview:
    id: str
    user_name: str
    rating: float
    title: str
    comment: str
    date: str
    verified_purchase: bool
    helpful_count: int
    size_fit: str
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'ProductReview':
        return cls(
            id=data.get('id', str(uuid.uuid4())),
            user_name=data.get('user_name', ''),
            rating=data.get('rating', 0.0),
            title=data.get('title', ''),
            comment=data.get('comment', ''),
            date=data.get('date', datetime.now().isoformat()),
            verified_purchase=data.get('verified_purchase', False),
            helpful_count=data.get('helpful_count', 0),
            size_fit=data.get('size_fit', 'درست'),
        )

@dataclass
class Product:
    id: str
    name: str
    description: str
    short_description: str
    category: str
    subcategory: str
    brand: str
    sku: str
    base_price: float
    sale_price: Optional[float]
    discount_percentage: Optional[int]
    currency: str
    status: ProductStatus
    material: str
    care_instructions: str
    main_image: str
    images: List[str]
    variants: List[ProductVariant]
    available_colors: List[str]
    available_sizes: List[str]
    size_chart: Dict[str, str]
    rating: float
    review_count: int
    reviews: List[ProductReview]
    features: List[str]
    specifications: Dict[str, str]
    tags: List[str]
    created_at: str
    updated_at: str
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Product':
        return cls(
            id=data.get('id', str(uuid.uuid4())),
            name=data.get('name', ''),
            description=data.get('description', ''),
            short_description=data.get('short_description', ''),
            category=data.get('category', ''),
            subcategory=data.get('subcategory', ''),
            brand=data.get('brand', ''),
            sku=data.get('sku', ''),
            base_price=data.get('base_price', 0.0),
            sale_price=data.get('sale_price'),
            discount_percentage=data.get('discount_percentage'),
            currency=data.get('currency', 'تومان'),
            status=ProductStatus(data.get('status', ProductStatus.AVAILABLE.value)),
            material=data.get('material', ''),
            care_instructions=data.get('care_instructions', ''),
            main_image=data.get('main_image', ''),
            images=data.get('images', []),
            variants=[ProductVariant.from_dict(v) for v in data.get('variants', [])],
            available_colors=data.get('available_colors', []),
            available_sizes=data.get('available_sizes', []),
            size_chart=data.get('size_chart', {}),
            rating=data.get('rating', 0.0),
            review_count=data.get('review_count', 0),
            reviews=[ProductReview.from_dict(r) for r in data.get('reviews', [])],
            features=data.get('features', []),
            specifications=data.get('specifications', {}),
            tags=data.get('tags', []),
            created_at=data.get('created_at', datetime.now().isoformat()),
            updated_at=data.get('updated_at', datetime.now().isoformat()),
        )
    
    @property
    def current_price(self) -> float:
        return self.sale_price if self.sale_price else self.base_price
    
    @property
    def is_on_sale(self) -> bool:
        return self.sale_price is not None and self.sale_price < self.base_price
    
    @property
    def total_stock(self) -> int:
        return sum(variant.stock_quantity for variant in self.variants)

class ProductManager:
    def __init__(self):
        current_dir = os.path.dirname(os.path.abspath(__file__))
        self.data_file = os.path.join(current_dir, '..', 'assets', 'data', 'products.json')
        self.products: List[Product] = []
        self.load_products()
    
    def load_products(self):
        try:
            with open(self.data_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
                for product_data in data.get('products', []):
                    self.products.append(Product.from_dict(product_data))
        except FileNotFoundError:
            self._create_sample_women_products()
    
    def _create_sample_women_products(self):
        sample_products = [
            {
                "id": str(uuid.uuid4()),
                "name": "پیراهن مجلسی ابریشمی گل‌دار",
                "description": "پیراهن مجلسی فوق‌العاده شیک از جنس ابریشم طبیعی با طرح گل‌های ظریف. مناسب برای مهمانی‌ها و مجالس خاص.",
                "short_description": "پیراهن مجلسی ابریشمی با طراحی شیک",
                "category": "پیراهن و لباس",
                "subcategory": "پیراهن مجلسی",
                "brand": "الگانت",
                "sku": "ELG-DRESS-001",
                "base_price": 1450000,
                "sale_price": 1015000,
                "discount_percentage": 30,
                "currency": "تومان",
                "status": ProductStatus.AVAILABLE.value,
                "material": "ابریشم طبیعی 100%",
                "care_instructions": "شستشو با آب سرد، خشک کردن در سایه",
                "main_image": "/assets/products/dress_silk_main.jpg",
                "images": [
                    "/assets/products/dress_1.jpg",
                    "/assets/products/dress_2.jpg",
                    "/assets/products/dress_3.jpg"
                ],
                "variants": [
                    {
                        "id": str(uuid.uuid4()),
                        "color": "مشکی",
                        "color_hex": "#000000",
                        "size": "S",
                        "sku": "ELG-DRESS-001-BLACK-S",
                        "price": 1015000,
                        "stock_quantity": 3,
                        "images": []
                    },
                    {
                        "id": str(uuid.uuid4()),
                        "color": "سرمه‌ای",
                        "color_hex": "#191970",
                        "size": "M",
                        "sku": "ELG-DRESS-001-NAVY-M",
                        "price": 1015000,
                        "stock_quantity": 2,
                        "images": []
                    }
                ],
                "available_colors": ["مشکی", "سرمه‌ای", "زرشکی"],
                "available_sizes": ["S", "M", "L", "XL"],
                "size_chart": {
                    "S": "سینه: 82-86 سم، کمر: 66-70 سم",
                    "M": "سینه: 86-90 سم، کمر: 70-74 سم",
                    "L": "سینه: 90-94 سم، کمر: 74-78 سم"
                },
                "rating": 4.8,
                "review_count": 27,
                "reviews": [
                    {
                        "id": str(uuid.uuid4()),
                        "user_name": "مریم احمدی",
                        "rating": 5.0,
                        "title": "فوق‌العاده زیبا",
                        "comment": "واقعاً محصول عالی بود. کیفیت ابریشم خیلی خوب و دوخت حرفه‌ای",
                        "verified_purchase": True,
                        "helpful_count": 15,
                        "size_fit": "درست"
                    }
                ],
                "features": [
                    "جنس ابریشم طبیعی",
                    "طراحی منحصر به فرد",
                    "دوخت دست",
                    "مناسب مجالس خاص"
                ],
                "specifications": {
                    "جنس": "ابریشم طبیعی",
                    "کشور سازنده": "ایران",
                    "نحوه شستشو": "شستشو با آب سرد"
                },
                "tags": ["مجلسی", "ابریشم", "شیک", "حراج"]
            },
            {
                "id": str(uuid.uuid4()),
                "name": "بلوز شیفونی آستین بلند",
                "description": "بلوز زیبا از جنس شیفون با آستین‌های بلند و طراحی مدرن",
                "short_description": "بلوز شیفونی شیک و راحت",
                "category": "تاپ و بلوز",
                "subcategory": "بلوز",
                "brand": "مدرن استایل",
                "sku": "MS-BLOUSE-001",
                "base_price": 680000,
                "sale_price": None,
                "discount_percentage": None,
                "currency": "تومان",
                "status": ProductStatus.AVAILABLE.value,
                "material": "شیفون پلی‌استر",
                "care_instructions": "شستشو با آب سرد، اتو با دمای کم",
                "main_image": "/assets/products/blouse_main.jpg",
                "images": [
                    "/assets/products/blouse_1.jpg",
                    "/assets/products/blouse_2.jpg"
                ],
                "variants": [
                    {
                        "id": str(uuid.uuid4()),
                        "color": "کرم",
                        "color_hex": "#F5F5DC",
                        "size": "M",
                        "sku": "MS-BLOUSE-001-CREAM-M",
                        "price": 680000,
                        "stock_quantity": 5,
                        "images": []
                    }
                ],
                "available_colors": ["کرم", "صورتی", "آبی"],
                "available_sizes": ["S", "M", "L", "XL"],
                "size_chart": {},
                "rating": 4.5,
                "review_count": 12,
                "reviews": [],
                "features": [
                    "جنس شیفون مرغوب",
                    "آستین بلند شیک",
                    "طراحی مدرن"
                ],
                "specifications": {
                    "جنس": "شیفون پلی‌استر",
                    "نوع آستین": "بلند"
                },
                "tags": ["بلوز", "شیفون", "مدرن"]
            },
            {
                "id": str(uuid.uuid4()),
                "name": "شلوار جین اسکینی زنانه",
                "description": "شلوار جین اسکینی با کیفیت عالی و برش مدرن",
                "short_description": "شلوار جین اسکینی راحت و شیک",
                "category": "شلوار و جین",
                "subcategory": "جین",
                "brand": "دنیم کالکشن",
                "sku": "DC-JEANS-001",
                "base_price": 890000,
                "sale_price": 712000,
                "discount_percentage": 20,
                "currency": "تومان",
                "status": ProductStatus.LIMITED.value,
                "material": "دنیم کاتن + الاستن",
                "care_instructions": "شستشو با آب سرد، خشک کردن طبیعی",
                "main_image": "/assets/products/jeans_main.jpg",
                "images": [
                    "/assets/products/jeans_1.jpg"
                ],
                "variants": [
                    {
                        "id": str(uuid.uuid4()),
                        "color": "آبی",
                        "color_hex": "#0047AB",
                        "size": "28",
                        "sku": "DC-JEANS-001-BLUE-28",
                        "price": 712000,
                        "stock_quantity": 2,
                        "images": []
                    }
                ],
                "available_colors": ["آبی", "مشکی"],
                "available_sizes": ["26", "28", "30", "32"],
                "size_chart": {},
                "rating": 4.6,
                "review_count": 18,
                "reviews": [],
                "features": [
                    "برش اسکینی مدرن",
                    "جنس دنیم با کیفیت",
                    "الاستیسیته عالی"
                ],
                "specifications": {
                    "جنس": "98% کاتن، 2% الاستن",
                    "نوع برش": "اسکینی"
                },
                "tags": ["جین", "اسکینی", "آبی", "حراج"]
            }
        ]
        
        os.makedirs(os.path.dirname(self.data_file), exist_ok=True)
        products_data = {"products": sample_products}
        
        with open(self.data_file, 'w', encoding='utf-8') as f:
            json.dump(products_data, f, ensure_ascii=False, indent=2)
        
        for product_data in sample_products:
            self.products.append(Product.from_dict(product_data))
    
    def get_all_products(self) -> List[Product]:
        return self.products
    
    def get_product_by_id(self, product_id: str) -> Optional[Product]:
        return next((p for p in self.products if p.id == product_id), None)
    
    def get_products_by_category(self, category: str) -> List[Product]:
        return [p for p in self.products if p.category == category]
    
    def search_products(self, query: str) -> List[Product]:
        query = query.lower()
        results = []
        for product in self.products:
            if (query in product.name.lower() or 
                query in product.description.lower() or
                query in product.brand.lower() or
                any(query in tag.lower() for tag in product.tags)):
                results.append(product)
        return results
