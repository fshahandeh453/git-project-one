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
    COMING_SOON = "به‌زودی"

class PriceChangeType(Enum):
    INCREASED = "افزایش"
    DECREASED = "کاهش"
    UNCHANGED = "بدون تغییر"

@dataclass
class WishlistItem:
    id: str
    product_id: str
    product_name: str
    product_image: str
    category: str
    brand: str
    current_price: float
    original_price: float
    discount_percentage: Optional[int]
    status: ProductStatus
    sizes_available: List[str]
    colors_available: List[str]
    price_change_type: PriceChangeType
    price_change_amount: float
    date_added: str
    last_price_check: str
    is_sale: bool
    rating: float
    review_count: int
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'WishlistItem':
        return cls(
            id=data.get('id', str(uuid.uuid4())),
            product_id=data.get('product_id', ''),
            product_name=data.get('product_name', ''),
            product_image=data.get('product_image', ''),
            category=data.get('category', ''),
            brand=data.get('brand', ''),
            current_price=data.get('current_price', 0.0),
            original_price=data.get('original_price', 0.0),
            discount_percentage=data.get('discount_percentage'),
            status=ProductStatus(data.get('status', ProductStatus.AVAILABLE.value)),
            sizes_available=data.get('sizes_available', []),
            colors_available=data.get('colors_available', []),
            price_change_type=PriceChangeType(data.get('price_change_type', PriceChangeType.UNCHANGED.value)),
            price_change_amount=data.get('price_change_amount', 0.0),
            date_added=data.get('date_added', datetime.now().isoformat()),
            last_price_check=data.get('last_price_check', datetime.now().isoformat()),
            is_sale=data.get('is_sale', False),
            rating=data.get('rating', 0.0),
            review_count=data.get('review_count', 0),
        )

class WishlistManager:
    def __init__(self):
        current_dir = os.path.dirname(os.path.abspath(__file__))
        self.data_file = os.path.join(current_dir, '..', 'assets', 'data', 'wishlist.json')
        self.wishlist_items: List[WishlistItem] = []
        self.load_wishlist()
    
    def load_wishlist(self):
        try:
            with open(self.data_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
                for item_data in data.get('items', []):
                    self.wishlist_items.append(WishlistItem.from_dict(item_data))
        except FileNotFoundError:
            self._create_sample_wishlist()
    
    def _create_sample_wishlist(self):
        sample_items = [
            {
                "id": str(uuid.uuid4()),
                "product_id": "dress_001",
                "product_name": "پیراهن مجلسی ابریشمی گل‌دار",
                "product_image": "/assets/products/dress_silk.jpg",
                "category": "پیراهن و لباس",
                "brand": "الگانت",
                "current_price": 1015000,
                "original_price": 1450000,
                "discount_percentage": 30,
                "status": ProductStatus.AVAILABLE.value,
                "sizes_available": ["S", "M", "L"],
                "colors_available": ["مشکی", "سرمه‌ای", "زرشکی"],
                "price_change_type": PriceChangeType.DECREASED.value,
                "price_change_amount": 50000,
                "is_sale": True,
                "rating": 4.8,
                "review_count": 27
            },
            {
                "id": str(uuid.uuid4()),
                "product_id": "blouse_001",
                "product_name": "بلوز شیفونی آستین بلند",
                "product_image": "/assets/products/blouse.jpg",
                "category": "تاپ و بلوز",
                "brand": "مدرن استایل",
                "current_price": 680000,
                "original_price": 680000,
                "discount_percentage": None,
                "status": ProductStatus.AVAILABLE.value,
                "sizes_available": ["S", "M", "L", "XL"],
                "colors_available": ["کرم", "صورتی", "آبی"],
                "price_change_type": PriceChangeType.UNCHANGED.value,
                "price_change_amount": 0,
                "is_sale": False,
                "rating": 4.5,
                "review_count": 12
            }
        ]
        
        os.makedirs(os.path.dirname(self.data_file), exist_ok=True)
        wishlist_data = {"items": sample_items}
        
        with open(self.data_file, 'w', encoding='utf-8') as f:
            json.dump(wishlist_data, f, ensure_ascii=False, indent=2)
        
        for item_data in sample_items:
            self.wishlist_items.append(WishlistItem.from_dict(item_data))
    
    def add_item(self, item: WishlistItem) -> bool:
        if not any(w.product_id == item.product_id for w in self.wishlist_items):
            self.wishlist_items.append(item)
            self._save_wishlist()
            return True
        return False
    
    def remove_item(self, item_id: str) -> bool:
        original_length = len(self.wishlist_items)
        self.wishlist_items = [w for w in self.wishlist_items if w.id != item_id]
        
        if len(self.wishlist_items) < original_length:
            self._save_wishlist()
            return True
        return False
    
    def get_all_items(self) -> List[WishlistItem]:
        return self.wishlist_items
    
    def get_items_by_category(self, category: str) -> List[WishlistItem]:
        return [item for item in self.wishlist_items if item.category == category]
    
    def get_available_items(self) -> List[WishlistItem]:
        return [item for item in self.wishlist_items if item.status == ProductStatus.AVAILABLE]
    
    def get_sale_items(self) -> List[WishlistItem]:
        return [item for item in self.wishlist_items if item.is_sale]
    
    def search_items(self, query: str) -> List[WishlistItem]:
        query = query.lower().strip()
        return [item for item in self.wishlist_items 
                if query in item.product_name.lower() or 
                   query in item.brand.lower() or
                   query in item.category.lower()]
    
    def get_categories(self) -> List[str]:
        categories = set(item.category for item in self.wishlist_items)
        return sorted(list(categories))
    
    def get_brands(self) -> List[str]:
        brands = set(item.brand for item in self.wishlist_items)
        return sorted(list(brands))
    
    def _save_wishlist(self):
        items_data = []
        for item in self.wishlist_items:
            item_dict = {
                'id': item.id,
                'product_id': item.product_id,
                'product_name': item.product_name,
                'product_image': item.product_image,
                'category': item.category,
                'brand': item.brand,
                'current_price': item.current_price,
                'original_price': item.original_price,
                'discount_percentage': item.discount_percentage,
                'status': item.status.value,
                'sizes_available': item.sizes_available,
                'colors_available': item.colors_available,
                'price_change_type': item.price_change_type.value,
                'price_change_amount': item.price_change_amount,
                'date_added': item.date_added,
                'last_price_check': item.last_price_check,
                'is_sale': item.is_sale,
                'rating': item.rating,
                'review_count': item.review_count,
            }
            items_data.append(item_dict)
        
        wishlist_data = {"items": items_data}
        
        with open(self.data_file, 'w', encoding='utf-8') as f:
            json.dump(wishlist_data, f, ensure_ascii=False, indent=2)
