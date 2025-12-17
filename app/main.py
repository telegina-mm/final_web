from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routes import admin, auth, comments, favorites, posts, ratings, users

app = FastAPI(title="Blog API", version="1.0.0", redirect_slashes=False)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(users.router)
app.include_router(posts.router)
app.include_router(comments.router)
app.include_router(ratings.router)
app.include_router(favorites.router)
app.include_router(admin.router)


@app.get("/")
async def root():
    return {"message": "Blog API is running. Go to /docs"}
