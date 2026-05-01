from datetime import datetime, timedelta, UTC
import uuid


BASE_PRODUCTS = [
    {
        "name": "Redmi Note 13 Pro+ 5G (256GB)",
        "brand": "Xiaomi",
        "category": "Mobiles",
        "subcategory": "Smartphones",
        "price": 26999,
        "original_price": 39999,
        "rating": 4.4,
        "num_reviews": 9012,
        "stock": 42,
        "tags": ["5G", "Camera", "Fast Charging"],
        "features": ["200MP Camera", "120W HyperCharge", "Curved AMOLED"],
        "specifications": {"RAM": "8GB", "Storage": "256GB", "Battery": "5000mAh"},
        "images": ["https://images.unsplash.com/photo-1592899677977-9c10ca588bbd?auto=format&fit=crop&w=1200&q=80"]
    },
    {
        "name": "boAt Rockerz 450 Bluetooth Headphones",
        "brand": "boAt",
        "category": "Electronics",
        "subcategory": "Headphones",
        "price": 1299,
        "original_price": 3990,
        "rating": 4.2,
        "num_reviews": 8461,
        "stock": 52,
        "tags": ["Audio", "Wireless", "Music"],
        "features": ["15H playback", "Lightweight", "Padded earcups"],
        "specifications": {"Type": "Wireless", "Playback": "15 hours", "Weight": "168g"},
        "images": ["https://images.unsplash.com/photo-1505740420928-5e560c06d30e?auto=format&fit=crop&w=1200&q=80"]
    },
    {
        "name": "Samsung 43\" Crystal 4K Smart TV",
        "brand": "Samsung",
        "category": "Electronics",
        "subcategory": "TVs",
        "price": 34990,
        "original_price": 58900,
        "rating": 4.5,
        "num_reviews": 3120,
        "stock": 15,
        "tags": ["TV", "Smart", "4K"],
        "features": ["Crystal 4K", "Tizen OS", "HDR 10+"],
        "specifications": {"Size": "43 inch", "Resolution": "4K", "Smart": "Yes"},
        "images": ["https://images.unsplash.com/photo-1593784991095-a205069470b6?auto=format&fit=crop&w=1200&q=80"]
    },
    {
        "name": "MacBook Air M2 8GB 256GB SSD",
        "brand": "Apple",
        "category": "Electronics",
        "subcategory": "Laptops",
        "price": 99990,
        "original_price": 114900,
        "rating": 4.8,
        "num_reviews": 2189,
        "stock": 8,
        "tags": ["Laptop", "Apple", "Premium"],
        "features": ["M2 Chip", "Liquid Retina Display", "18h Battery"],
        "specifications": {"RAM": "8GB", "Storage": "256GB SSD", "Processor": "M2"},
        "images": ["https://images.unsplash.com/photo-1517336714739-489689fd1ca8?auto=format&fit=crop&w=1200&q=80"]
    },
    {
        "name": "Nike Air Max 270 Running Shoes",
        "brand": "Nike",
        "category": "Fashion",
        "subcategory": "Footwear",
        "price": 6995,
        "original_price": 12495,
        "rating": 4.3,
        "num_reviews": 1150,
        "stock": 21,
        "tags": ["Shoes", "Running", "Sports"],
        "features": ["Air Max cushioning", "Breathable", "Lightweight"],
        "specifications": {"Material": "Mesh", "Sole": "Rubber", "Closure": "Lace-Up"},
        "images": ["https://images.unsplash.com/photo-1542291026-7eec264c27ff?auto=format&fit=crop&w=1200&q=80"]
    },
    {
        "name": "Instant Pot Duo 6-Quart Pressure Cooker",
        "brand": "Instant Pot",
        "category": "Home",
        "subcategory": "Appliances",
        "price": 7499,
        "original_price": 12999,
        "rating": 4.6,
        "num_reviews": 4012,
        "stock": 33,
        "tags": ["Cooking", "Appliance", "Kitchen"],
        "features": ["7-in-1 multi-cooker", "13 programs", "Stainless steel"],
        "specifications": {"Capacity": "6 Quart", "Material": "Stainless Steel", "Power": "1000W"},
        "images": ["https://images.unsplash.com/photo-1585515656973-6f33f08ad4b5?auto=format&fit=crop&w=1200&q=80"]
    },
    {
        "name": "Men's Cotton Kurta Pyjama Set (XL)",
        "brand": "Manyavar",
        "category": "Fashion",
        "subcategory": "Clothing",
        "price": 1299,
        "original_price": 2999,
        "rating": 4.1,
        "num_reviews": 845,
        "stock": 45,
        "tags": ["Ethnic", "Clothing", "Men"],
        "features": ["100% Cotton", "Comfortable fit", "Festive wear"],
        "specifications": {"Material": "Cotton", "Size": "XL", "Type": "Set"},
        "images": ["https://images.unsplash.com/photo-1596455607563-ad6193f76b17?auto=format&fit=crop&w=1200&q=80"]
    },
    {
        "name": "Puma Pioneer 25L Backpack",
        "brand": "Puma",
        "category": "Fashion",
        "subcategory": "Accessories",
        "price": 999,
        "original_price": 2199,
        "rating": 4.0,
        "num_reviews": 1130,
        "stock": 67,
        "tags": ["Bags", "Travel", "School"],
        "features": ["25L Capacity", "Laptop sleeve", "Water resistant"],
        "specifications": {"Capacity": "25L", "Material": "Polyester", "Compartments": "2"},
        "images": ["https://images.unsplash.com/photo-1553062407-98eeb64c6a62?auto=format&fit=crop&w=1200&q=80"]
    },
    {
        "name": "Noise ColorFit Pro 4 AMOLED Smartwatch",
        "brand": "Noise",
        "category": "Electronics",
        "subcategory": "Smartwatches",
        "price": 3499,
        "original_price": 7999,
        "rating": 4.2,
        "num_reviews": 3215,
        "stock": 25,
        "tags": ["Watch", "Smart", "AMOLED"],
        "features": ["AMOLED Display", "BT Calling", "Heart Rate Monitor"],
        "specifications": {"Display": "AMOLED", "Battery": "7 Days", "Calling": "Yes"},
        "images": ["https://images.unsplash.com/photo-1546868871-7041f2a55e12?auto=format&fit=crop&w=1200&q=80"]
    },
    {
        "name": "Tata Consumer Grocery Combo Pack",
        "brand": "Tata",
        "category": "Grocery",
        "subcategory": "Pantry",
        "price": 499,
        "original_price": 799,
        "rating": 4.4,
        "num_reviews": 2133,
        "stock": 80,
        "tags": ["Grocery", "Combo", "Food"],
        "features": ["Salt, Tea, Spices", "Premium Quality", "Value Pack"],
        "specifications": {"Type": "Combo Pack", "Weight": "2kg", "Brand": "Tata"},
        "images": ["https://images.unsplash.com/photo-1542838132-92c53300491e?auto=format&fit=crop&w=1200&q=80"]
    },
    {
        "name": "Samsung Galaxy M14 5G",
        "brand": "Samsung",
        "category": "Mobiles",
        "subcategory": "Smartphones",
        "price": 12999,
        "original_price": 15999,
        "rating": 4.3,
        "num_reviews": 2314,
        "stock": 18,
        "tags": ["5G", "Battery", "Budget"],
        "features": ["6000mAh battery", "50MP camera", "Exynos processor"],
        "specifications": {"RAM": "6GB", "Storage": "128GB", "Battery": "6000mAh"},
        "images": [
            "https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?auto=format&fit=crop&w=1200&q=80",
            "https://images.unsplash.com/photo-1580910051074-3eb694886505?auto=format&fit=crop&w=1200&q=80"
        ]
    },
    {
        "name": "boAt Rockerz 450",
        "brand": "boAt",
        "category": "Electronics",
        "subcategory": "Headphones",
        "price": 1499,
        "original_price": 3990,
        "rating": 4.2,
        "num_reviews": 8461,
        "stock": 52,
        "tags": ["Audio", "Wireless", "Music"],
        "features": ["15H playback", "Lightweight", "Padded earcups"],
        "specifications": {"Type": "Wireless", "Playback": "15 hours", "Weight": "168g"},
        "images": [
            "https://images.unsplash.com/photo-1505740420928-5e560c06d30e?auto=format&fit=crop&w=1200&q=80",
            "https://images.unsplash.com/photo-1484704849700-f032a568e944?auto=format&fit=crop&w=1200&q=80"
        ]
    },
    {
        "name": "ASUS Vivobook 15",
        "brand": "ASUS",
        "category": "Electronics",
        "subcategory": "Laptops",
        "price": 42990,
        "original_price": 52990,
        "rating": 4.5,
        "num_reviews": 943,
        "stock": 11,
        "tags": ["Laptop", "Student", "Office"],
        "features": ["15.6-inch display", "SSD storage", "Thin and light"],
        "specifications": {"RAM": "16GB", "Storage": "512GB SSD", "Processor": "Intel i5"},
        "images": [
            "https://images.unsplash.com/photo-1496181133206-80ce9b88a853?auto=format&fit=crop&w=1200&q=80",
            "https://images.unsplash.com/photo-1517336714739-489689fd1ca8?auto=format&fit=crop&w=1200&q=80"
        ]
    },
    {
        "name": "Puma Flex Runner",
        "brand": "Puma",
        "category": "Fashion",
        "subcategory": "Footwear",
        "price": 2499,
        "original_price": 4999,
        "rating": 4.1,
        "num_reviews": 1874,
        "stock": 26,
        "tags": ["Shoes", "Running", "Men"],
        "features": ["Mesh upper", "Soft cushioning", "Daily comfort"],
        "specifications": {"Material": "Mesh", "Closure": "Lace-Up", "Sole": "Rubber"},
        "images": [
            "https://images.unsplash.com/photo-1542291026-7eec264c27ff?auto=format&fit=crop&w=1200&q=80",
            "https://images.unsplash.com/photo-1543508282-6319a3e2621f?auto=format&fit=crop&w=1200&q=80"
        ]
    },
    {
        "name": "Prestige Air Fryer",
        "brand": "Prestige",
        "category": "Home",
        "subcategory": "Kitchen Appliances",
        "price": 5499,
        "original_price": 7995,
        "rating": 4.4,
        "num_reviews": 1217,
        "stock": 15,
        "tags": ["Kitchen", "Healthy Cooking", "Appliance"],
        "features": ["Digital controls", "Low-oil cooking", "Compact body"],
        "specifications": {"Capacity": "4.5L", "Power": "1500W", "Warranty": "1 year"},
        "images": [
            "https://images.unsplash.com/photo-1585515656973-6f33f08ad4b5?auto=format&fit=crop&w=1200&q=80",
            "https://images.unsplash.com/photo-1556911220-bff31c812dba?auto=format&fit=crop&w=1200&q=80"
        ]
    },
    {
        "name": "Noise ColorFit Pulse 3",
        "brand": "Noise",
        "category": "Electronics",
        "subcategory": "Smartwatches",
        "price": 1799,
        "original_price": 6999,
        "rating": 4.0,
        "num_reviews": 3821,
        "stock": 37,
        "tags": ["Watch", "Fitness", "Bluetooth"],
        "features": ["Bluetooth calling", "SpO2 tracking", "100+ watch faces"],
        "specifications": {"Display": "1.96 inch", "Battery": "7 days", "Calling": "Yes"},
        "images": [
            "https://images.unsplash.com/photo-1546868871-7041f2a55e12?auto=format&fit=crop&w=1200&q=80",
            "https://images.unsplash.com/photo-1523275335684-37898b6baf30?auto=format&fit=crop&w=1200&q=80"
        ]
    }
    ,
    {
        "name": "Apple iPhone 14",
        "brand": "Apple",
        "category": "Mobiles",
        "subcategory": "Smartphones",
        "price": 58999,
        "original_price": 69999,
        "rating": 4.6,
        "num_reviews": 18423,
        "stock": 9,
        "tags": ["iOS", "Camera", "Premium"],
        "features": ["A15 Bionic", "12MP dual camera", "Ceramic Shield"],
        "specifications": {"RAM": "6GB", "Storage": "128GB", "Chip": "A15 Bionic"},
        "images": [
            "https://images.unsplash.com/photo-1510557880182-3eec8b342a96?auto=format&fit=crop&w=1200&q=80",
            "https://images.unsplash.com/photo-1523206489230-c012c64b2b48?auto=format&fit=crop&w=1200&q=80"
        ]
    },
    {
        "name": "OnePlus Nord CE 3 Lite",
        "brand": "OnePlus",
        "category": "Mobiles",
        "subcategory": "Smartphones",
        "price": 18999,
        "original_price": 21999,
        "rating": 4.4,
        "num_reviews": 6721,
        "stock": 21,
        "tags": ["5G", "Fast charging", "Value"],
        "features": ["108MP camera", "67W SUPERVOOC", "120Hz display"],
        "specifications": {"RAM": "8GB", "Storage": "128GB", "Charging": "67W"},
        "images": [
            "https://images.unsplash.com/photo-1592899677977-9c10ca588bbd?auto=format&fit=crop&w=1200&q=80",
            "https://images.unsplash.com/photo-1556656793-08538906a9f8?auto=format&fit=crop&w=1200&q=80"
        ]
    },
    {
        "name": "Xiaomi Redmi Note 13",
        "brand": "Xiaomi",
        "category": "Mobiles",
        "subcategory": "Smartphones",
        "price": 16999,
        "original_price": 20999,
        "rating": 4.3,
        "num_reviews": 9122,
        "stock": 34,
        "tags": ["AMOLED", "Camera", "Budget"],
        "features": ["120Hz AMOLED", "Snapdragon chipset", "5000mAh battery"],
        "specifications": {"RAM": "8GB", "Storage": "128GB", "Battery": "5000mAh"},
        "images": [
            "https://images.unsplash.com/photo-1601972599720-bd6cbd86cb57?auto=format&fit=crop&w=1200&q=80",
            "https://images.unsplash.com/photo-1526045478516-99145907023c?auto=format&fit=crop&w=1200&q=80"
        ]
    },
    {
        "name": "Sony WH-CH720N",
        "brand": "Sony",
        "category": "Electronics",
        "subcategory": "Headphones",
        "price": 8990,
        "original_price": 14990,
        "rating": 4.5,
        "num_reviews": 3129,
        "stock": 17,
        "tags": ["ANC", "Wireless", "Audio"],
        "features": ["Noise cancelling", "35H battery", "Multipoint connection"],
        "specifications": {"Type": "Wireless", "ANC": "Yes", "Battery": "35 hours"},
        "images": [
            "https://images.unsplash.com/photo-1519671482749-fd09be7ccebf?auto=format&fit=crop&w=1200&q=80",
            "https://images.unsplash.com/photo-1524678606370-a47ad25cb82a?auto=format&fit=crop&w=1200&q=80"
        ]
    },
    {
        "name": "JBL Flip 6",
        "brand": "JBL",
        "category": "Electronics",
        "subcategory": "Speakers",
        "price": 9999,
        "original_price": 13999,
        "rating": 4.6,
        "num_reviews": 2088,
        "stock": 23,
        "tags": ["Speaker", "Bluetooth", "Waterproof"],
        "features": ["IP67 waterproof", "Deep bass", "12 hours playtime"],
        "specifications": {"Waterproof": "IP67", "Battery": "12 hours", "Power": "30W"},
        "images": [
            "https://images.unsplash.com/photo-1545454675-3531b543be5d?auto=format&fit=crop&w=1200&q=80",
            "https://images.unsplash.com/photo-1526170375885-4d8ecf77b99f?auto=format&fit=crop&w=1200&q=80"
        ]
    },
    {
        "name": "Dell Inspiron 14",
        "brand": "Dell",
        "category": "Electronics",
        "subcategory": "Laptops",
        "price": 54990,
        "original_price": 69990,
        "rating": 4.4,
        "num_reviews": 1327,
        "stock": 12,
        "tags": ["Laptop", "Office", "SSD"],
        "features": ["14-inch FHD", "512GB SSD", "Backlit keyboard"],
        "specifications": {"RAM": "16GB", "Storage": "512GB SSD", "Processor": "Intel i5"},
        "images": [
            "https://images.unsplash.com/photo-1525547719571-a2d4ac8945e2?auto=format&fit=crop&w=1200&q=80",
            "https://images.unsplash.com/photo-1515879218367-8466d910aaa4?auto=format&fit=crop&w=1200&q=80"
        ]
    },
    {
        "name": "HP Pavilion Gaming 15",
        "brand": "HP",
        "category": "Electronics",
        "subcategory": "Laptops",
        "price": 62990,
        "original_price": 82990,
        "rating": 4.3,
        "num_reviews": 988,
        "stock": 7,
        "tags": ["Gaming", "Laptop", "Performance"],
        "features": ["144Hz display", "Dedicated graphics", "Fast SSD"],
        "specifications": {"RAM": "16GB", "Storage": "512GB SSD", "GPU": "RTX 3050"},
        "images": [
            "https://images.unsplash.com/photo-1525971977907-3fdd9a5c3f0a?auto=format&fit=crop&w=1200&q=80",
            "https://images.unsplash.com/photo-1518770660439-4636190af475?auto=format&fit=crop&w=1200&q=80"
        ]
    },
    {
        "name": "Nike Revolution 7",
        "brand": "Nike",
        "category": "Fashion",
        "subcategory": "Footwear",
        "price": 3599,
        "original_price": 4995,
        "rating": 4.4,
        "num_reviews": 2110,
        "stock": 31,
        "tags": ["Shoes", "Running", "Unisex"],
        "features": ["Foam midsole", "Breathable upper", "Everyday run"],
        "specifications": {"Material": "Mesh", "Closure": "Lace-Up", "Sole": "Rubber"},
        "images": [
            "https://images.unsplash.com/photo-1528701800489-20be3c3ea8ad?auto=format&fit=crop&w=1200&q=80",
            "https://images.unsplash.com/photo-1460353581641-37baddab0fa2?auto=format&fit=crop&w=1200&q=80"
        ]
    },
    {
        "name": "Levi's 511 Slim Jeans",
        "brand": "Levi's",
        "category": "Fashion",
        "subcategory": "Clothing",
        "price": 3299,
        "original_price": 4999,
        "rating": 4.3,
        "num_reviews": 1544,
        "stock": 44,
        "tags": ["Jeans", "Denim", "Men"],
        "features": ["Slim fit", "Stretch denim", "Everyday wear"],
        "specifications": {"Fit": "Slim", "Material": "Cotton blend", "Waist": "32"},
        "images": [
            "https://images.unsplash.com/photo-1542272604-787c3835535d?auto=format&fit=crop&w=1200&q=80",
            "https://images.unsplash.com/photo-1520975916090-3105956dac38?auto=format&fit=crop&w=1200&q=80"
        ]
    },
    {
        "name": "Adidas Essentials Hoodie",
        "brand": "Adidas",
        "category": "Fashion",
        "subcategory": "Clothing",
        "price": 2799,
        "original_price": 3999,
        "rating": 4.5,
        "num_reviews": 1298,
        "stock": 28,
        "tags": ["Hoodie", "Winter", "Unisex"],
        "features": ["Soft fleece", "Regular fit", "Kangaroo pocket"],
        "specifications": {"Fit": "Regular", "Material": "Fleece", "Sleeve": "Long"},
        "images": [
            "https://images.unsplash.com/photo-1520975682032-1d253f2f7a76?auto=format&fit=crop&w=1200&q=80",
            "https://images.unsplash.com/photo-1520975683636-4c5b7d61c0f7?auto=format&fit=crop&w=1200&q=80"
        ]
    },
    {
        "name": "L'Oréal Paris Serum",
        "brand": "L'Oréal Paris",
        "category": "Beauty",
        "subcategory": "Skincare",
        "price": 799,
        "original_price": 1099,
        "rating": 4.4,
        "num_reviews": 6422,
        "stock": 58,
        "tags": ["Skincare", "Serum", "Glow"],
        "features": ["Lightweight", "Hydrating", "Daily use"],
        "specifications": {"Size": "30ml", "Type": "Serum", "Skin": "All"},
        "images": [
            "https://images.unsplash.com/photo-1556228578-8c89e6adf883?auto=format&fit=crop&w=1200&q=80",
            "https://images.unsplash.com/photo-1522335789203-aabd1fc54bc9?auto=format&fit=crop&w=1200&q=80"
        ]
    },
    {
        "name": "The Ordinary Niacinamide 10%",
        "brand": "The Ordinary",
        "category": "Beauty",
        "subcategory": "Skincare",
        "price": 999,
        "original_price": 1399,
        "rating": 4.6,
        "num_reviews": 5187,
        "stock": 41,
        "tags": ["Skincare", "Niacinamide", "Serum"],
        "features": ["Controls oil", "Reduces blemishes", "Daily routine"],
        "specifications": {"Size": "30ml", "Type": "Serum", "Skin": "Oily/Combo"},
        "images": [
            "https://images.unsplash.com/photo-1612810436541-33669b1d5d04?auto=format&fit=crop&w=1200&q=80",
            "https://images.unsplash.com/photo-1556228578-99d3b8b2b6c3?auto=format&fit=crop&w=1200&q=80"
        ]
    },
    {
        "name": "Maybelline Matte Lipstick",
        "brand": "Maybelline",
        "category": "Beauty",
        "subcategory": "Makeup",
        "price": 549,
        "original_price": 799,
        "rating": 4.3,
        "num_reviews": 7320,
        "stock": 63,
        "tags": ["Makeup", "Lipstick", "Matte"],
        "features": ["Long lasting", "Smooth finish", "Bold colors"],
        "specifications": {"Finish": "Matte", "Weight": "3.9g", "Type": "Stick"},
        "images": [
            "https://images.unsplash.com/photo-1522335789203-8a0f4a7b5c65?auto=format&fit=crop&w=1200&q=80",
            "https://images.unsplash.com/photo-1512496015851-a90fb38ba796?auto=format&fit=crop&w=1200&q=80"
        ]
    },
    {
        "name": "Philips Air Purifier 1000i",
        "brand": "Philips",
        "category": "Home",
        "subcategory": "Appliances",
        "price": 9999,
        "original_price": 14999,
        "rating": 4.5,
        "num_reviews": 1422,
        "stock": 16,
        "tags": ["Home", "Air", "Health"],
        "features": ["HEPA filtration", "Sleep mode", "Air quality sensor"],
        "specifications": {"Coverage": "Up to 300 sq ft", "Filter": "HEPA", "Noise": "Low"},
        "images": [
            "https://images.unsplash.com/photo-1582719478141-7a7b7a87c7b6?auto=format&fit=crop&w=1200&q=80",
            "https://images.unsplash.com/photo-1582719478250-c89cae4dc85b?auto=format&fit=crop&w=1200&q=80"
        ]
    },
    {
        "name": "IKEA Study Lamp",
        "brand": "IKEA",
        "category": "Home",
        "subcategory": "Lighting",
        "price": 1299,
        "original_price": 1999,
        "rating": 4.4,
        "num_reviews": 889,
        "stock": 39,
        "tags": ["Home", "Lamp", "Desk"],
        "features": ["Adjustable arm", "Warm light", "Compact"],
        "specifications": {"Power": "LED", "Color": "Warm white", "Type": "Desk"},
        "images": [
            "https://images.unsplash.com/photo-1519710164239-da123dc03ef4?auto=format&fit=crop&w=1200&q=80",
            "https://images.unsplash.com/photo-1519710887722-3a0f8b38f13b?auto=format&fit=crop&w=1200&q=80"
        ]
    },
    {
        "name": "Godrej Interio Office Chair",
        "brand": "Godrej Interio",
        "category": "Home",
        "subcategory": "Furniture",
        "price": 7499,
        "original_price": 9999,
        "rating": 4.2,
        "num_reviews": 674,
        "stock": 14,
        "tags": ["Chair", "Ergonomic", "Office"],
        "features": ["Lumbar support", "Adjustable height", "Breathable mesh"],
        "specifications": {"Material": "Mesh", "Support": "Lumbar", "Base": "Nylon"},
        "images": [
            "https://images.unsplash.com/photo-1524758631624-e2822e304c36?auto=format&fit=crop&w=1200&q=80",
            "https://images.unsplash.com/photo-1549497538-303791108f95?auto=format&fit=crop&w=1200&q=80"
        ]
    }
]


def slugify(value: str) -> str:
    return value.lower().replace("&", "and").replace("'", "").replace(" ", "-")


def generate_seed_products() -> list[dict]:
    seeded_products: list[dict] = []
    now = datetime.now(UTC)

    for index in range(80):
        base = BASE_PRODUCTS[index % len(BASE_PRODUCTS)]
        created_at = now - timedelta(days=index)
        updated_at = created_at + timedelta(hours=index % 5)
        suffix = index // len(BASE_PRODUCTS) + 1
        name = f"{base['name']} {suffix}" if suffix > 1 else base["name"]
        price = float(base["price"] + (index % 4) * 350)
        original_price = float(base["original_price"] + (index % 3) * 500)
        discount_percent = round(((original_price - price) / original_price) * 100, 2)

        seeded_products.append(
            {
                "id": str(uuid.uuid4()),
                "name": name,
                "slug": slugify(name),
                "description": f"{name} delivers reliable performance, great value pricing, and strong everyday usability.",
                "brand": base["brand"],
                "category": base["category"],
                "subcategory": base["subcategory"],
                "price": price,
                "original_price": original_price,
                "discount_percent": discount_percent,
                "currency": "INR",
                "images": base["images"],
                "thumbnail": base["images"][0],
                "rating": base["rating"],
                "num_reviews": base["num_reviews"] + index * 7,
                "stock": max(3, base["stock"] - (index % 6)),
                "is_available": True,
                "tags": base["tags"],
                "features": base["features"],
                "specifications": base["specifications"],
                "created_at": created_at.isoformat(),
                "updated_at": updated_at.isoformat()
            }
        )

    return seeded_products
