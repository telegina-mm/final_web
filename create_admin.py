"""
Скрипт для создания администратора
Запустите: python create_admin.py
"""
import asyncio
from sqlalchemy.orm import Session

from app.database.base import SessionLocal
from app.database.models import User
from app.core.security import get_password_hash


def create_admin_user():
    """Создает пользователя с ролью admin"""
    db: Session = SessionLocal()
    try:
        # Проверяем, есть ли уже админ
        admin = db.query(User).filter(User.role == "admin").first()
        if admin:
            print(f"Администратор уже существует: {admin.username}")
            return

        # Создаем админа
        admin = User(
            username="admin",
            email="admin@example.com",
            password_hash=get_password_hash("admin123"),
            role="admin",
        )
        db.add(admin)
        db.commit()
        db.refresh(admin)
        print("✅ Администратор создан успешно!")
        print(f"   Логин: admin")
        print(f"   Пароль: admin123")
        print(f"   Email: admin@example.com")
    except Exception as e:
        print(f"❌ Ошибка: {e}")
        db.rollback()
    finally:
        db.close()


if __name__ == "__main__":
    create_admin_user()

