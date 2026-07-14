from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from app.schemas.auth import UserCreate, UserLogin, Token
from app.repositories.user_repository import UserRepository
from app.utils.security import verify_password, create_access_token


class AuthService:
    def __init__(self, db: Session):
        self.db = db
        self.user_repo = UserRepository(db)

    def register(self, user_create: UserCreate) -> Token:
        existing_user = self.user_repo.get_user_by_email(user_create.email)
        if existing_user:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email already registered"
            )
        user = self.user_repo.create_user(user_create)
        access_token = create_access_token(data={"sub": user.email})
        return Token(access_token=access_token)

    def login(self, user_login: UserLogin) -> Token:
        user = self.user_repo.get_user_by_email(user_login.email)
        if not user or not verify_password(user_login.password, user.hashed_password):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid email or password",
                headers={"WWW-Authenticate": "Bearer"},
            )
        access_token = create_access_token(data={"sub": user.email})
        return Token(access_token=access_token)
