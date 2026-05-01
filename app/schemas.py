from datetime import datetime

from pydantic import BaseModel, Field


class SignupRequest(BaseModel):
    name: str = Field(min_length=2, max_length=80)
    email: str = Field(min_length=5, max_length=255)
    password: str = Field(min_length=6, max_length=128)


class LoginRequest(BaseModel):
    email: str = Field(min_length=5, max_length=255)
    password: str = Field(min_length=6, max_length=128)


class UserResponse(BaseModel):
    id: str
    name: str
    email: str
    is_admin: bool
    created_at: datetime


class AuthResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user: UserResponse


class ProductResponse(BaseModel):
    id: str
    name: str
    slug: str
    description: str
    brand: str
    category: str
    subcategory: str
    price: float
    original_price: float
    discount_percent: float
    currency: str
    images: list[str]
    thumbnail: str
    rating: float
    num_reviews: int
    stock: int
    is_available: bool
    tags: list[str]
    features: list[str]
    specifications: dict[str, str]
    created_at: datetime
    updated_at: datetime


class ProductListResponse(BaseModel):
    products: list[ProductResponse]
    total: int


class CategoryResponse(BaseModel):
    name: str
    count: int


class BannerSlide(BaseModel):
    id: str
    title: str
    subtitle: str
    cta: str
    theme: str


class DealCard(BaseModel):
    title: str
    subtitle: str
    savings: str
    category: str


class BrandOffer(BaseModel):
    brand: str
    offer: str
    category: str


class VideoAd(BaseModel):
    id: str
    title: str
    subtitle: str
    brand: str
    placement: str
    video_url: str
    cta: str


class HomeFeedResponse(BaseModel):
    banners: list[BannerSlide]
    flash_sale: list[ProductResponse]
    top_picks: list[ProductResponse]
    deals: list[DealCard]
    brand_offers: list[BrandOffer]
    video_ads: list[VideoAd]


class AIChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=500)


class AIChatResponse(BaseModel):
    reply: str
