from pydantic import BaseModel, Field
from typing import Optional

class CameraBase(BaseModel):
    name: str = Field(..., example="Front Entrance Camera")
    location: str = Field(..., example="Front Entrance")
    stream_url: str = Field(..., example="rtsp://192.168.1.10/stream")
    is_active: bool = Field(default=True)

class CameraCreate(CameraBase):
    pass

class CameraUpdate(CameraBase):
    name: Optional[str] = None
    location: Optional[str] = None
    stream_url: Optional[str] = None
    is_active: Optional[bool] = None

class Camera(CameraBase):
    id: int

    class Config:
        orm_mode = True
