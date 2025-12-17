from datetime import datetime, timedelta

from sqlalchemy import or_
from sqlalchemy.orm import Session

from app.core.security import get_password_hash, verify_password, create_access_token
from app.database.models import User, Subscription
from app.models.user import UserCreate, UserUpdate, UserLogin, Token


class UserService:
    async def get_all_users(
        self, db: Session, skip: int = 0, limit: int = 100, search: str | None = None
    ) -> list[User]:
        query = db.query(User)
        if search:
            query = query.filter(
                or_(
                    User.username.ilike(f"%{search}%"),
                    User.email.ilike(f"%{search}%"),
                )
            )
        return query.offset(skip).limit(limit).all()

    async def get_user_by_id(self, db: Session, user_id: int) -> User | None:
        return db.query(User).filter(User.id == user_id).first()

    async def get_user_by_username(self, db: Session, username: str) -> User | None:
        return db.query(User).filter(User.username == username).first()

    async def get_user_by_email(self, db: Session, email: str) -> User | None:
        return db.query(User).filter(User.email == email).first()

    async def create_user(self, db: Session, user_data: UserCreate) -> User:
        if await self.get_user_by_username(db, user_data.username):
            raise ValueError("User with this username already exists")
        if await self.get_user_by_email(db, user_data.email):
            raise ValueError("User with this email already exists")

        try:
            password_hash = get_password_hash(user_data.password)
        except Exception as e:
            raise ValueError(f"Error hashing password: {str(e)}") from e

        user = User(
            username=user_data.username,
            email=user_data.email,
            password_hash=password_hash,
            role="user",
        )
        db.add(user)
        db.commit()
        db.refresh(user)
        return user

    async def update_user(
        self, db: Session, user_id: int, user_data: UserUpdate, current_user: User
    ) -> User | None:
        user = await self.get_user_by_id(db, user_id)
        if not user:
            return None

        if current_user.role != "admin" and current_user.id != user_id:
            raise ValueError("You can only update your own profile")

        if user_data.username and user_data.username != user.username:
            if await self.get_user_by_username(db, user_data.username):
                raise ValueError("User with this username already exists")
            user.username = user_data.username

        if user_data.email and user_data.email != user.email:
            if await self.get_user_by_email(db, user_data.email):
                raise ValueError("User with this email already exists")
            user.email = user_data.email

        if user_data.password:
            try:
                user.password_hash = get_password_hash(user_data.password)
            except Exception as e:
                raise ValueError(f"Error hashing password: {str(e)}") from e

        db.commit()
        db.refresh(user)
        return user

    async def delete_user(self, db: Session, user_id: int, current_user: User) -> bool:
        user = await self.get_user_by_id(db, user_id)
        if not user:
            return False

        if current_user.role != "admin" and current_user.id != user_id:
            raise ValueError("You can only delete your own account")

        db.delete(user)
        db.commit()
        return True

    async def authenticate_user(self, db: Session, login_data: UserLogin) -> Token | None:
        user = await self.get_user_by_username(db, login_data.username)
        if not user:
            return None

        if not verify_password(login_data.password, user.password_hash):
            return None

        access_token_expires = timedelta(minutes=30)
        access_token = create_access_token(
            data={"sub": user.id, "username": user.username, "role": user.role},
            expires_delta=access_token_expires,
        )
        return Token(access_token=access_token, token_type="bearer")

    async def subscribe(self, db: Session, subscriber_id: int, target_user_id: int) -> bool:
        if subscriber_id == target_user_id:
            raise ValueError("Cannot subscribe to yourself")

        existing = (
            db.query(Subscription)
            .filter(
                Subscription.subscriber_id == subscriber_id,
                Subscription.target_user_id == target_user_id,
            )
            .first()
        )
        if existing:
            return False

        subscription = Subscription(
            subscriber_id=subscriber_id, target_user_id=target_user_id
        )
        db.add(subscription)
        db.commit()
        return True

    async def unsubscribe(self, db: Session, subscriber_id: int, target_user_id: int) -> bool:
        subscription = (
            db.query(Subscription)
            .filter(
                Subscription.subscriber_id == subscriber_id,
                Subscription.target_user_id == target_user_id,
            )
            .first()
        )
        if not subscription:
            return False

        db.delete(subscription)
        db.commit()
        return True


user_service = UserService()
