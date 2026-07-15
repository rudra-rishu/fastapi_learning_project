from API.routers.admin_router import router as admin_router
from API.routers.student_router import router as student_router

from fastapi import APIRouter

master_router=APIRouter()
master_router.include_router(admin_router)
master_router.include_router(student_router)


