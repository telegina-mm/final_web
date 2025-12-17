from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.dependencies import get_db
from app.database.models import User, Post, Comment, Rating, Favorite

router = APIRouter(prefix="/api/admin", tags=["admin"])


@router.get("/users")
async def get_all_users_with_passwords(db: Session = Depends(get_db)):
    """Получить всех пользователей с паролями (для просмотра БД)"""
    users = db.query(User).all()
    return [
        {
            "id": u.id,
            "username": u.username,
            "email": u.email,
            "password": u.password_hash,  # Пароль в открытом виде (для лабораторной работы)
            "role": u.role,
            "created_at": u.created_at.isoformat() if u.created_at else None,
            "updated_at": u.updated_at.isoformat() if u.updated_at else None,
        }
        for u in users
    ]


@router.put("/users/{user_id}/role")
async def change_user_role(
    user_id: int,
    role: str,
    db: Session = Depends(get_db),
):
    """Изменить роль пользователя (для лабораторной работы - без проверки прав)"""
    if role not in ["user", "admin"]:
        raise HTTPException(status_code=400, detail="Role must be 'user' or 'admin'")
    
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    user.role = role
    db.commit()
    db.refresh(user)
    
    return {
        "id": user.id,
        "username": user.username,
        "role": user.role,
        "message": f"Role changed to {role}",
    }


@router.get("/posts")
async def get_all_posts(db: Session = Depends(get_db)):
    """Получить все посты"""
    posts = db.query(Post).all()
    return [
        {
            "id": p.id,
            "author_id": p.author_id,
            "title": p.title,
            "content": p.content[:200] + "..." if len(p.content) > 200 else p.content,  # Обрезаем для таблицы
            "created_at": p.created_at.isoformat() if p.created_at else None,
            "updated_at": p.updated_at.isoformat() if p.updated_at else None,
        }
        for p in posts
    ]


@router.get("/comments")
async def get_all_comments(db: Session = Depends(get_db)):
    """Получить все комментарии"""
    comments = db.query(Comment).all()
    return [
        {
            "id": c.id,
            "post_id": c.post_id,
            "author_id": c.author_id,
            "content": c.content[:200] + "..." if len(c.content) > 200 else c.content,
            "created_at": c.created_at.isoformat() if c.created_at else None,
            "updated_at": c.updated_at.isoformat() if c.updated_at else None,
        }
        for c in comments
    ]


@router.get("/ratings")
async def get_all_ratings(db: Session = Depends(get_db)):
    """Получить все оценки"""
    ratings = db.query(Rating).all()
    return [
        {
            "id": r.id,
            "user_id": r.user_id,
            "post_id": r.post_id,
            "value": r.value,
            "created_at": r.created_at.isoformat() if r.created_at else None,
        }
        for r in ratings
    ]


@router.get("/favorites")
async def get_all_favorites(db: Session = Depends(get_db)):
    """Получить все избранное"""
    favorites = db.query(Favorite).all()
    return [
        {
            "id": f.id,
            "user_id": f.user_id,
            "post_id": f.post_id,
            "created_at": f.created_at.isoformat() if f.created_at else None,
        }
        for f in favorites
    ]


@router.get("/stats")
async def get_stats(db: Session = Depends(get_db)):
    """Получить статистику"""
    users_count = db.query(User).count()
    posts_count = db.query(Post).count()
    comments_count = db.query(Comment).count()
    ratings_count = db.query(Rating).count()
    favorites_count = db.query(Favorite).count()
    
    return {
        "users": users_count,
        "posts": posts_count,
        "comments": comments_count,
        "ratings": ratings_count,
        "favorites": favorites_count,
    }
