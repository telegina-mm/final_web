from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app.core.cache import delete_cache_pattern, get_cache, set_cache
from app.core.dependencies import get_current_user, get_db
from app.database.models import User
from app.models.post import Post as PostModel, PostCreate, PostUpdate
from app.services.post_service import post_service

router = APIRouter(prefix="/api/posts", tags=["posts"])


@router.get("", response_model=list[PostModel])
async def get_posts(
    skip: int = Query(0, ge=0),
    limit: int = Query(10, ge=1, le=100),
    search: str | None = Query(None),
    author_id: int | None = Query(None),
    db: Session = Depends(get_db),
):
    cache_key = f"posts:skip:{skip}:limit:{limit}:search:{search}:author:{author_id}"
    cached = await get_cache(cache_key)
    if cached:
        return cached

    posts = await post_service.get_all_posts(
        db, skip=skip, limit=limit, search=search, author_id=author_id
    )
    result = [
        PostModel(
            id=p.id,
            authorId=p.author_id,
            title=p.title,
            content=p.content,
            createdAt=p.created_at,
            updatedAt=p.updated_at,
            averageRating=p.averageRating,
            ratingCount=p.ratingCount,
            favoriteCount=p.favoriteCount,
            commentCount=p.commentCount,
        )
        for p in posts
    ]
    await set_cache(cache_key, result, expire=60)
    return result


@router.get("/{post_id}", response_model=PostModel)
async def get_post(post_id: int, db: Session = Depends(get_db)):
    cache_key = f"post:{post_id}"
    cached = await get_cache(cache_key)
    if cached:
        return cached

    post = await post_service.get_post(db, post_id)
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")

    result = PostModel(
        id=post.id,
        authorId=post.author_id,
        title=post.title,
        content=post.content,
        createdAt=post.created_at,
        updatedAt=post.updated_at,
        averageRating=post.averageRating,
        ratingCount=post.ratingCount,
        favoriteCount=post.favoriteCount,
        commentCount=post.commentCount,
    )
    await set_cache(cache_key, result, expire=300)
    return result


@router.post("", response_model=PostModel, status_code=status.HTTP_201_CREATED)
async def create_post(
    post: PostCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    new_post = await post_service.create_post(db, post, current_user.id)
    await delete_cache_pattern("posts:*")
    return PostModel(
        id=new_post.id,
        authorId=new_post.author_id,
        title=new_post.title,
        content=new_post.content,
        createdAt=new_post.created_at,
        updatedAt=new_post.updated_at,
        averageRating=None,
        ratingCount=0,
        favoriteCount=0,
        commentCount=0,
    )


@router.put("/{post_id}", response_model=PostModel)
async def update_post(
    post_id: int,
    post: PostUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    try:
        updated_post = await post_service.update_post(
            db, post_id, post, current_user.id, is_admin=current_user.role == "admin"
        )
        if not updated_post:
            raise HTTPException(status_code=404, detail="Post not found")

        await delete_cache_pattern("posts:*")
        await delete_cache_pattern(f"post:{post_id}")

        return PostModel(
            id=updated_post.id,
            authorId=updated_post.author_id,
            title=updated_post.title,
            content=updated_post.content,
            createdAt=updated_post.created_at,
            updatedAt=updated_post.updated_at,
            averageRating=updated_post.averageRating,
            ratingCount=updated_post.ratingCount,
            favoriteCount=updated_post.favoriteCount,
            commentCount=updated_post.commentCount,
        )
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN, detail=str(e)
        ) from None


@router.delete("/{post_id}")
async def delete_post(
    post_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    try:
        success = await post_service.delete_post(
            db, post_id, current_user.id, is_admin=current_user.role == "admin"
        )
        if not success:
            raise HTTPException(status_code=404, detail="Post not found")

        await delete_cache_pattern("posts:*")
        await delete_cache_pattern(f"post:{post_id}")

        return {"message": "Post deleted successfully"}
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN, detail=str(e)
        ) from None


@router.get("/search/fulltext", response_model=list[PostModel])
async def fulltext_search(
    q: str = Query(..., min_length=1),
    skip: int = Query(0, ge=0),
    limit: int = Query(10, ge=1, le=100),
    db: Session = Depends(get_db),
):
    cache_key = f"search:{q}:skip:{skip}:limit:{limit}"
    cached = await get_cache(cache_key)
    if cached:
        return cached

    posts = await post_service.fulltext_search(db, q, skip=skip, limit=limit)
    result = [
        PostModel(
            id=p.id,
            authorId=p.author_id,
            title=p.title,
            content=p.content,
            createdAt=p.created_at,
            updatedAt=p.updated_at,
            averageRating=p.averageRating,
            ratingCount=p.ratingCount,
            favoriteCount=p.favoriteCount,
            commentCount=p.commentCount,
        )
        for p in posts
    ]
    await set_cache(cache_key, result, expire=300)
    return result
