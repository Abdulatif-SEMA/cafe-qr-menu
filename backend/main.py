import os
import uuid
from typing import Optional
from backend.database import CafeInfo, MenuItem, get_db
from fastapi import Depends, FastAPI, File, Header, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from sqlalchemy.orm import Session

app = FastAPI(title="QR Cafe Menu API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

UPLOAD_DIR = "frontend/uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)
app.mount("/uploads", StaticFiles(directory=UPLOAD_DIR), name="uploads")

ADMIN_PASSWORD = "admin123"


class MenuUpdate(BaseModel):
  price: Optional[int] = None
  is_available: Optional[bool] = None
  image_url: Optional[str] = None


class MenuCreate(BaseModel):
  category: str
  name_ru: str
  name_ky: str
  name_en: str
  desc_ru: str
  desc_ky: str
  desc_en: str
  price: int
  image_url: str = ""


class CafeInfoUpdate(BaseModel):
  name: str
  phone: str
  address_ru: str
  address_ky: str
  address_en: str


@app.get("/")
def serve_menu():
  return FileResponse("frontend/index.html")


@app.get("/admin")
def serve_admin():
  return FileResponse("frontend/admin.html")


@app.get("/qr")
def serve_qr():
  return FileResponse("frontend/qr_gen.html")


@app.get("/api/info")
def get_info(db: Session = Depends(get_db)):
  info = db.query(CafeInfo).first()
  if not info:
    info = CafeInfo()
    db.add(info)
    db.commit()
    db.refresh(info)
  return info


@app.put("/api/info")
def update_info(
    data: CafeInfoUpdate,
    x_admin_password: str = Header(default=""),
    db: Session = Depends(get_db),
):
  if x_admin_password != ADMIN_PASSWORD:
    raise HTTPException(status_code=401, detail="Неверный пароль")
  info = db.query(CafeInfo).first()
  if not info:
    info = CafeInfo()
    db.add(info)
  info.name = data.name
  info.phone = data.phone
  info.address_ru = data.address_ru
  info.address_ky = data.address_ky
  info.address_en = data.address_en
  db.commit()
  db.refresh(info)
  return info


@app.post("/api/upload")
async def upload_image(
    file: UploadFile = File(...),
    x_admin_password: str = Header(default=""),
):
  if x_admin_password != ADMIN_PASSWORD:
    raise HTTPException(status_code=401, detail="Неверный пароль")
  ext = os.path.splitext(file.filename or "")[1].lower()
  if ext not in [".jpg", ".jpeg", ".png", ".webp"]:
    raise HTTPException(status_code=400, detail="Только JPG, PNG или WEBP")
  filename = f"{uuid.uuid4().hex}{ext}"
  filepath = os.path.join(UPLOAD_DIR, filename)
  with open(filepath, "wb") as f:
    f.write(await file.read())
  return {"url": f"/uploads/{filename}"}


@app.get("/api/menu")
def get_menu(db: Session = Depends(get_db)):
  return db.query(MenuItem).all()


@app.put("/api/menu/{item_id}")
def update_item(
    item_id: int,
    data: MenuUpdate,
    x_admin_password: str = Header(default=""),
    db: Session = Depends(get_db),
):
  if x_admin_password != ADMIN_PASSWORD:
    raise HTTPException(status_code=401, detail="Неверный пароль")
  item = db.query(MenuItem).filter(MenuItem.id == item_id).first()
  if not item:
    raise HTTPException(status_code=404, detail="Блюдо не найдено")
  if data.price is not None:
    item.price = data.price
  if data.is_available is not None:
    item.is_available = data.is_available
  if data.image_url is not None:
    item.image_url = data.image_url
  db.commit()
  db.refresh(item)
  return item


@app.post("/api/menu")
def create_item(
    data: MenuCreate,
    x_admin_password: str = Header(default=""),
    db: Session = Depends(get_db),
):
  if x_admin_password != ADMIN_PASSWORD:
    raise HTTPException(status_code=401, detail="Неверный пароль")
  item = MenuItem(**data.model_dump(), is_available=True)
  db.add(item)
  db.commit()
  db.refresh(item)
  return item


@app.delete("/api/menu/{item_id}")
def delete_item(
    item_id: int,
    x_admin_password: str = Header(default=""),
    db: Session = Depends(get_db),
):
  if x_admin_password != ADMIN_PASSWORD:
    raise HTTPException(status_code=401, detail="Неверный пароль")
  item = db.query(MenuItem).filter(MenuItem.id == item_id).first()
  if not item:
    raise HTTPException(status_code=404, detail="Блюдо не найдено")
  db.delete(item)
  db.commit()
  return {"ok": True}