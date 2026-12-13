from sqlalchemy import Boolean, Column, Integer, String, create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

DATABASE_URL = "sqlite:///./backend/cafe.db"

engine = create_engine(
    DATABASE_URL, connect_args={"check_same_thread": False}
)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


class MenuItem(Base):
  __tablename__ = "menu_items"

  id = Column(Integer, primary_key=True, index=True)
  category = Column(String, index=True)
  name_ru = Column(String)
  name_ky = Column(String)
  name_en = Column(String)
  desc_ru = Column(String)
  desc_ky = Column(String)
  desc_en = Column(String)
  price = Column(Integer)
  image_url = Column(String, default="")
  is_available = Column(Boolean, default=True)


class CafeInfo(Base):
  __tablename__ = "cafe_info"

  id = Column(Integer, primary_key=True, index=True)
  name = Column(String, default="ALAI KITCHEN")
  phone = Column(String, default="+996 555 000 000")
  address_ru = Column(String, default="г. Ош, ул. Ленина, 100")
  address_ky = Column(String, default="Ош ш., Ленин көч., 100")
  address_en = Column(String, default="100 Lenin St, Osh")


Base.metadata.create_all(bind=engine)


def get_db():
  db = SessionLocal()
  try:
    yield db
  finally:
    db.close()