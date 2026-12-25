from sqlalchemy import String ,BigInteger ,DateTime
from sqlalchemy.orm import Mapped, mapped_column
from config.database import Base
from datetime import datetime, timezone
import uuid

class Item(Base):
    __tablename__ = "items"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100))


class FileDetail(Base):
    __tablename__ = "file_details"

    id: Mapped[str] = mapped_column(
        String(36),
        primary_key=True,
        default=lambda: str(uuid.uuid4())
    )

    file_name: Mapped[str] = mapped_column(String(256), nullable=False)

    storage_key: Mapped[str] = mapped_column(
        String(512),
        nullable=False,
        unique=True
    )

    storage_type: Mapped[str] = mapped_column(
        String(50),
        default="local"
    )

    content_type: Mapped[str] = mapped_column(
        String(100),
        nullable=True
    )

    file_size: Mapped[int] = mapped_column(
        BigInteger,
        nullable=False
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc)
    )