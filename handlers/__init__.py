from aiogram import Router
from .start import router as start_router
from .set_profile import router as set_profile_router
from .check_progress import router as check_progress_router

def setup_routers() -> Router:
    router = Router()
    router.include_router(start_router)
    router.include_router(set_profile_router)
    router.include_router(check_progress_router)
    return router