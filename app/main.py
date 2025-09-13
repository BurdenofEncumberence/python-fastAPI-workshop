from fastapi import FastAPI
from app.core.db import Base, engine

# from app.features.songs.models import Item
from app.features.songs.router import router as songs_router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="FastAPI Vertical Slice (Repo + Service)")
app.include_router(songs_router)

