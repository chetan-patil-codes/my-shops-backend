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
