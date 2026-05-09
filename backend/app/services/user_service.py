from sqlalchemy.orm import Session
from sqlalchemy import select
from app.models.user import User as UserModel
from app.schemas.user import UserCreate

class UserService:
    @staticmethod
    def list_users(db: Session):
        return db.execute(select(UserModel)).scalars().all()

    @staticmethod
    def create_user(db: Session, user: UserCreate):
        usr = UserModel(**user.dict())
        db.add(usr)
        db.commit()
        db.refresh(usr)
        return usr

    @staticmethod
    def get_user(db: Session, user_id: int):
        return db.get(UserModel, user_id)

    @staticmethod
    def update_user(db: Session, user_id: int, user: UserCreate):
        usr = db.get(UserModel, user_id)
        if not usr:
            return None
        for key, value in user.dict(exclude_unset=True).items():
            setattr(usr, key, value)
        db.commit()
        db.refresh(usr)
        return usr

    @staticmethod
    def delete_user(db: Session, user_id: int):
        usr = db.get(UserModel, user_id)
        if not usr:
            return False
        db.delete(usr)
        db.commit()
        return True
