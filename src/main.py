from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from src.config.settings import settings

def create_app() -> FastAPI:

    app = FastAPI(
        title=settings.app.NAME,
        version=settings.app.VERSION,
        debug=settings.app.DEBUG,
        docs_url="/docs" if not settings.app.is_production else None,
        redoc_url="/redoc" if not settings.app.is_production else None
    )

    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"] if not settings.app.is_production else [],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"]
    )

    @app.get("/health",tags=["Infrastructure"])
    async def health():
        return {"status": "healthy",
                "app_name": settings.app.NAME,
                "environment": settings.app.ENVIRONMENT,
                "version": settings.app.VERSION
                }

    return app

app = create_app()
