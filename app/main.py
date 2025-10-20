from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.security import SecurityHeadersMiddleware, MaxBodySizeMiddleware


app = FastAPI(
    title="AgroHub Auth API",
    description="Сервис авторизации для AgroHub",
    version="1.0.0",
    docs_url="/docs",       # путь для Swagger UI
    redoc_url="/redoc",     # путь для ReDoc
    openapi_url="/openapi.json",  # путь для OpenAPI JSON
    )

app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://52.foxminded.space"],
    allow_methods=["GET", "POST", "PATCH", "DELETE"],
    allow_headers=["Authorization", "Content-type"],
    allow_credentials=True,
)

app.add_middleware(SecurityHeadersMiddleware)
app.add_middleware(MaxBodySizeMiddleware, max_body = 10*1024*1024)