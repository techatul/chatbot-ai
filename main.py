from fastapi import FastAPI
from app.api.routes import router
from app.dependencies.middleware import logging_middleware
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# app.middleware("http")(logging_middleware)

app.include_router(router)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # restrict later
    allow_methods=["*"],
    allow_headers=["*"],
)