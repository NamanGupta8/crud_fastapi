from fastapi import APIRouter
from src.routes.crud import router as crud_router
router = APIRouter()

router.include_router(crud_router, prefix="/crud", tags=["CRUD"])