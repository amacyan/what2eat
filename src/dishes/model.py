from sqlalchemy import Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from src.core.base_model import Base, DateTimeMixin

class Dish(Base, DateTimeMixin):
    """
    菜品模型类，继承自自定义的 SQLAlchemy 基类和时间戳混入类
    """
    __tablename__ = "dishes"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(255), unique=True, nullable=False)
    description: Mapped[str | None] = mapped_column(Text)

