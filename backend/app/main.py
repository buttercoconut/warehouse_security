from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes.camera import router as camera_router
from app.routes.user import router as user_router

app = FastAPI(title="Warehouse Security API")

# CORS 설정 (프론트엔드와 통신을 위해)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],  # Vue dev server
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 라우터 등록
app.include_router(user_router, prefix="/users", tags=["users"])
app.include_router(camera_router, prefix="/cameras", tags=["cameras"])

@app.get("/")
async def root():
    return {"message": "Warehouse Security API is running."}
