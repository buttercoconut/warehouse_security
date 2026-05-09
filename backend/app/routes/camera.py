from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from app.models.camera import Camera, CameraCreate, CameraUpdate
from app.services.camera_service import CameraService
from app.database import get_db

router = APIRouter()

@router.get("/", response_model=List[Camera])
async def list_cameras(db: Session = Depends(get_db)):
    return CameraService.list_cameras(db)

@router.post("/", response_model=Camera, status_code=status.HTTP_201_CREATED)
async def create_camera(camera: CameraCreate, db: Session = Depends(get_db)):
    return CameraService.create_camera(db, camera)

@router.get("/{camera_id}", response_model=Camera)
async def get_camera(camera_id: int, db: Session = Depends(get_db)):
    cam = CameraService.get_camera(db, camera_id)
    if not cam:
        raise HTTPException(status_code=404, detail="Camera not found")
    return cam

@router.put("/{camera_id}", response_model=Camera)
async def update_camera(camera_id: int, camera: CameraUpdate, db: Session = Depends(get_db)):
    cam = CameraService.update_camera(db, camera_id, camera)
    if not cam:
        raise HTTPException(status_code=404, detail="Camera not found")
    return cam

@router.delete("/{camera_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_camera(camera_id: int, db: Session = Depends(get_db)):
    success = CameraService.delete_camera(db, camera_id)
    if not success:
        raise HTTPException(status_code=404, detail="Camera not found")
    return
