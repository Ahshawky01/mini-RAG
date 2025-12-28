from fastapi import FastAPI, APIRouter
import os
base_router = APIRouter(
    prefix="/api/v1", # base prefix for all routes in this router
    tags=["api_v1"] # tags for the router
)

@base_router.get("/")
async def welcome():
    app_name = os.getenv("APP_NAME")
    app_version = os.getenv("APP_VERSION")
    return {
        "app_name" : app_name,
        "app_version" : app_version
    }