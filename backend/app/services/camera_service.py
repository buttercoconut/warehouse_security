from sqlalchemy.orm import Session
from sqlalchemy import select
from app.models.camera import Camera as CameraModel
from app.schemas.camera import CameraCreate, CameraUpdate

class CameraService:
    @staticmethod
    def list_cameras(db: Session):
        return db.execute(select(CameraModel)).scalars().all()

    @staticmethod
    def create_camera(db: Session, camera: CameraCreate):
        cam = CameraModel(**camera.dict())
        db.add(cam)
        db.commit()
        db.refresh(cam)
        return cam

    @staticmethod
    def get_camera(db: Session, camera_id: int):
        return db.get(CameraModel, camera_id)

    @staticmethod
    def update_camera(db: Session, camera_id: int, camera: CameraUpdate):
        cam = db.get(CameraModel, camera_id)
        if not cam:
            return None
        for key, value in camera.dict(exclude_unset=True).items():
            setattr(cam, key, value)
        db.commit()
        db.refresh(cam)
        return cam

    @staticmethod
    def delete_camera(db: Session, camera_id: int):
        cam = db.get(CameraModel, camera_id)
        if not cam:
            return False
        db.delete(cam)
        db.commit()
        return True
