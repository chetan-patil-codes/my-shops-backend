from collections import Counter
from datetime import datetime
import sqlite3
from typing import Any

from .database import db_cursor, dumps, loads
from .seed_data import generate_seed_products


PRODUCT_COLUMNS = """
    id, name, slug, description, brand, category, subcategory,
    price, original_price, discount_percent, currency, images, thumbnail,
    rating, num_reviews, stock, is_available, tags, features, specifications,
    created_at, updated_at
"""


def initialize_database() -> None:
    with db_cursor() as cursor:
        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS users (
                id TEXT PRIMARY KEY,
                name TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE,
                password_hash TEXT NOT NULL,
                is_admin INTEGER NOT NULL DEFAULT 0,
                created_at TEXT NOT NULL
            )
            """
        )
        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS products (
                id TEXT PRIMARY KEY,
                name TEXT NOT NULL,
                slug TEXT NOT NULL UNIQUE,
                description TEXT NOT NULL,
                brand TEXT NOT NULL,
                category TEXT NOT NULL,
                subcategory TEXT NOT NULL,
                price REAL NOT NULL,
                original_price REAL NOT NULL,
                discount_percent REAL NOT NULL,
                currency TEXT NOT NULL,
                images TEXT NOT NULL,
                thumbnail TEXT NOT NULL,
                rating REAL NOT NULL,
                num_reviews INTEGER NOT NULL,
                stock INTEGER NOT NULL,
                is_available INTEGER NOT NULL,
                tags TEXT NOT NULL,
                features TEXT NOT NULL,
                specifications TEXT NOT NULL,
                created_at TEXT NOT NULL,
                updated_at TEXT NOT NULL
            )
            """
        )
    seed_products()


def seed_products() -> None:
    with db_cursor() as cursor:
        existing_slugs = {
            row["slug"]
            for row in cursor.execute("SELECT slug FROM products").fetchall()
        }

        for product in generate_seed_products():
            if product["slug"] in existing_slugs:
                continue
            cursor.execute(
                f"""
                INSERT INTO products ({PRODUCT_COLUMNS})
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    product["id"],
                    product["name"],
                    product["slug"],
                    product["description"],
                    product["brand"],
                    product["category"],
                    product["subcategory"],
                    product["price"],
                    product["original_price"],
                    product["discount_percent"],
                    product["currency"],
                    dumps(product["images"]),
                    product["thumbnail"],
                    product["rating"],
                    product["num_reviews"],
                    product["stock"],
                    int(product["is_available"]),
                    dumps(product["tags"]),
                    dumps(product["features"]),
                    dumps(product["specifications"]),
                    product["created_at"],
                    product["updated_at"]
                ),
            )
            existing_slugs.add(product["slug"])


def row_to_product(row: sqlite3.Row) -> dict[str, Any]:
    return {
        "id": row["id"],
        "name": row["name"],
        "slug": row["slug"],
        "description": row["description"],
        "brand": row["brand"],
        "category": row["category"],
        "subcategory": row["subcategory"],
        "price": row["price"],
        "original_price": row["original_price"],
        "discount_percent": row["discount_percent"],
        "currency": row["currency"],
        "images": loads(row["images"]) or [],
        "thumbnail": row["thumbnail"],
        "rating": row["rating"],
        "num_reviews": row["num_reviews"],
        "stock": row["stock"],
        "is_available": bool(row["is_available"]),
        "tags": loads(row["tags"]) or [],
        "features": loads(row["features"]) or [],
        "specifications": loads(row["specifications"]) or {},
        "created_at": datetime.fromisoformat(row["created_at"]),
        "updated_at": datetime.fromisoformat(row["updated_at"]),
    }


def list_products(search: str | None = None, category: str | None = None) -> list[dict]:
    query = f"SELECT {PRODUCT_COLUMNS} FROM products WHERE 1=1"
    params: list[Any] = []

    if search:
        query += " AND (LOWER(name) LIKE ? OR LOWER(brand) LIKE ? OR LOWER(category) LIKE ?)"
        term = f"%{search.lower()}%"
        params.extend([term, term, term])

    if category:
        query += " AND LOWER(category) = ?"
        params.append(category.lower())

    query += " ORDER BY updated_at DESC"

    with db_cursor() as cursor:
        rows = cursor.execute(query, params).fetchall()
        return [row_to_product(row) for row in rows]


def get_product_by_slug(slug: str) -> dict | None:
    with db_cursor() as cursor:
        row = cursor.execute(
            f"SELECT {PRODUCT_COLUMNS} FROM products WHERE slug = ?",
            (slug,),
        ).fetchone()
    return row_to_product(row) if row else None


def list_categories() -> list[dict]:
    products = list_products()
    counts = Counter(product["category"] for product in products)
    return [{"name": name, "count": count} for name, count in sorted(counts.items())]


def get_home_feed() -> dict[str, list[dict]]:
    products = list_products()

    banners = [
        {
            "id": "mobiles-fest",
            "title": "Mobiles Fest",
            "subtitle": "Up to 40% off on top smartphones",
            "cta": "Shop now",
            "theme": "midnight"
        },
        {
            "id": "big-deals",
            "title": "Big Deals Days",
            "subtitle": "Big launch offers across fashion, home, and electronics",
            "cta": "Explore deals",
            "theme": "sunset"
        },
        {
            "id": "electronics-sale",
            "title": "Electronics Sale",
            "subtitle": "Laptops, audio, and wearables at sharp prices",
            "cta": "Grab offer",
            "theme": "forest"
        }
    ]

    deals = [
        {
            "title": "Laptops",
            "subtitle": "From INR 19,990",
            "savings": "Save up to INR 30,000",
            "category": "Electronics"
        },
        {
            "title": "Smartphones",
            "subtitle": "From INR 8,999",
            "savings": "Exchange bonuses live",
            "category": "Mobiles"
        },
        {
            "title": "Fashion Picks",
            "subtitle": "From INR 799",
            "savings": "Styles under daily deals",
            "category": "Fashion"
        },
        {
            "title": "Beauty Essentials",
            "subtitle": "From INR 349",
            "savings": "Top skincare offers",
            "category": "Beauty"
        }
    ]

    brand_offers = [
        {"brand": "Samsung", "offer": "Up to 30% off", "category": "Mobiles"},
        {"brand": "Apple", "offer": "Exchange bonus + EMI", "category": "Mobiles"},
        {"brand": "Nike", "offer": "Up to 50% off", "category": "Fashion"},
        {"brand": "Sony", "offer": "Top rated audio deals", "category": "Electronics"},
        {"brand": "Philips", "offer": "Home upgrade offers", "category": "Home"},
        {"brand": "Maybelline", "offer": "Beauty combos live", "category": "Beauty"}
    ]

    video_ads = [
        {
            "id": "hero-samsung",
            "title": "Samsung Galaxy S24 Ultra",
            "subtitle": "Galaxy AI is here. Welcome to the era of mobile AI.",
            "brand": "Samsung",
            "placement": "hero",
            "video_url": "https://www.youtube.com/embed/UPZX7B_xyJc?autoplay=1&mute=1&loop=1&controls=0&playlist=UPZX7B_xyJc",
            "cta": "Shop Now"
        },
        {
            "id": "strip-apple",
            "title": "Apple iPhone 15 Pro Max",
            "subtitle": "Titanium. So strong. So light. So Pro.",
            "brand": "Apple",
            "placement": "strip",
            "video_url": "https://www.youtube.com/embed/xqyUdNxWazA?autoplay=1&mute=1&loop=1&controls=0&playlist=xqyUdNxWazA",
            "cta": "Buy Now"
        },
        {
            "id": "grid-nike",
            "title": "Nike Air picks",
            "subtitle": "Running favorites with standout comfort.",
            "brand": "Nike",
            "placement": "grid",
            "video_url": "https://cdn.coverr.co/videos/coverr-athlete-tying-shoes-1572351159914?download=1080p",
            "cta": "Shop Nike"
        },
        {
            "id": "grid-oneplus",
            "title": "OnePlus performance",
            "subtitle": "Fast charging and smooth displays.",
            "brand": "OnePlus",
            "placement": "grid",
            "video_url": "https://cdn.coverr.co/videos/coverr-person-using-a-smartphone-1572966587536?download=1080p",
            "cta": "Shop OnePlus"
        },
        {
            "id": "grid-sony",
            "title": "Sony audio",
            "subtitle": "Premium sound and commute-ready ANC.",
            "brand": "Sony",
            "placement": "grid",
            "video_url": "https://cdn.coverr.co/videos/coverr-woman-listening-to-music-1578848497039?download=1080p",
            "cta": "Shop Sony"
        }
    ]

    return {
        "banners": banners,
        "flash_sale": products[:5],
        "top_picks": products[5:10],
        "deals": deals,
        "brand_offers": brand_offers,
        "video_ads": video_ads
    }


def build_ai_reply(message: str) -> str:
    normalized = message.lower()
    products = list_products(search=message)

    if "order" in normalized:
        return "You can track placed, shipped, out-for-delivery, and delivered items from the Orders page in MY shops."

    if "return" in normalized:
        return "Most products on MY shops support easy returns depending on category and seller policy. Open the Help or product page for return details."

    if "deal" in normalized or "offer" in normalized:
        return "Today's top deals are strongest across Mobiles, Electronics, and Fashion. Check the Flash Sale and Top Brand Offers sections on the homepage."

    if products:
        top_matches = ", ".join(product["name"] for product in products[:3])
        return f"I found these relevant products for you: {top_matches}. You can search further or open the products page for more options."

    return "I can help you discover products, compare categories, explain returns, and guide you to the best offers on MY shops."
