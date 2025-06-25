import os
from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from app.db.models import *
from app.db.database import create_db
from app.services.inference_service import get_inference
from app.utils.logger import setup_logger
from app.routes import cameras, employees, reports, actions, users, inference

logger = setup_logger("main")

@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("Starting WorkTimeVision backend")

    engine = create_db()
    logger.info(f'Database created, engine: {engine.url}')
    inference = get_inference()
    logger.info("AI models loaded successfully")
    
    yield
    
    logger.info("Shutting down application")

app = FastAPI(
    title="WorkTimeVision API",
    description="Backend для системы анализа рабочего времени сотрудников",
    version="1.0.0",
    lifespan=lifespan,
    redirect_slashes=False
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(cameras.router, prefix="/api/v1", tags=["Cameras"])
app.include_router(actions.router, prefix="/api/v1", tags=["Actions"])
app.include_router(users.router, prefix="/api/v1", tags=["Users"])
app.include_router(employees.router, prefix="/api/v1", tags=["Employees"])
app.include_router(reports.router, prefix="/api/v1", tags=["Reports"])
app.include_router(inference.router, prefix="/api/v1", tags=["Inference"])

@app.get("/health", tags=["System"])
async def health_check():
    return {"status": "OK", "version": app.version}