import os

from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware

from .auth import CurrentUser, authenticate_user, build_auth_response, create_user
from .repository import (
    build_ai_reply,
    get_home_feed,
    get_product_by_slug,
    initialize_database,
    list_categories,
    list_products,
)
from .schemas import (
    AIChatRequest,
    AIChatResponse,
    AuthResponse,
    CategoryResponse,
    HomeFeedResponse,
    LoginRequest,
    ProductListResponse,
    ProductResponse,
    SignupRequest,
    UserResponse,
)


app = FastAPI(title="MyShops API", version="1.0.0")

frontend_origins_env = os.getenv("FRONTEND_ORIGINS", "")
frontend_origins = [origin.strip() for origin in frontend_origins_env.split(",") if origin.strip()]

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://127.0.0.1:3000",
        *frontend_origins,
    ],
    allow_origin_regex=r"https://.*\.vercel\.app",
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
def on_startup():
    initialize_database()


@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.post("/auth/signup", response_model=AuthResponse, status_code=201)
def signup(payload: SignupRequest):
    user = create_user(payload)
    return build_auth_response(user)


@app.post("/auth/login", response_model=AuthResponse)
def login(payload: LoginRequest):
    user = authenticate_user(payload)
    return build_auth_response(user)


@app.get("/auth/me", response_model=UserResponse)
def get_me(current_user=CurrentUser):
    return current_user


@app.get("/products", response_model=ProductListResponse)
def get_products(
    search: str | None = Query(default=None, max_length=100),
    category: str | None = Query(default=None, max_length=80),
):
    products = list_products(search=search, category=category)
    return {"products": products, "total": len(products)}


@app.get("/products/{slug}", response_model=ProductResponse)
def get_product(slug: str):
    product = get_product_by_slug(slug)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product


@app.get("/categories", response_model=list[CategoryResponse])
def get_categories():
    return list_categories()


@app.get("/home-feed", response_model=HomeFeedResponse)
def get_homepage_feed():
    return get_home_feed()


@app.post("/ai/chat", response_model=AIChatResponse)
def ai_chat(payload: AIChatRequest):
    return {"reply": build_ai_reply(payload.message)}
