from enum import Enum
from typing import Annotated, Optional
from sqlalchemy import (
    Computed,
    Index,
    String,
    ForeignKey,
)
from sqlalchemy import inspect
from sqlalchemy.orm import Mapped, mapped_column, relationship, DeclarativeBase

intpk = Annotated[int, mapped_column(primary_key=True)]


class ItemType(str, Enum):
    DEVICE = "device"
    DETAIL = "detail"
    ASSEMBLY = "assembly"
    STANDARDIZED_DETAIL = "standardized_detail"
    STANDARDIZED_DEVICE = "standardized_device"

class ItemRelationType(str, Enum):
    """
    Enumeration class for define relation to the original item
    STANDARD_ITEM uses to mark no manufacturer originals for standardized products
    """
    ORIGINAL = "original"
    FULL_ANALOG = "full_analog"
    SUBSTITUTE = "substitute"
    STANDARD_ITEM = "standard_item"


class Base(DeclarativeBase):
    def __repr__(self):
        columns = [column.key for column in inspect(self.__class__).columns]
        attrs = {attr: getattr(self, attr) for attr in columns}
        attr_lst = [f"{a_name}={a_value!r}" for a_name, a_value in attrs.items()]
        attr_str = ", ".join(attr_lst)
        class_name = self.__class__.__name__
        return f"{class_name}({attr_str})"

    def to_json(self):
        return {
            column.name: getattr(self, column.name) for column in self.__table__.columns
        }


class SparePartsItemOrm(Base):
    __tablename__ = 'spare_parts_table'
    id: Mapped[intpk]
    name: Mapped[str] = mapped_column(String(250), nullable=False)
    item_no: Mapped[str] = mapped_column(String(250))
    specification: Mapped[str | None] = mapped_column(String(50))
    full_name: Mapped[str] = mapped_column(
        String(500),
        Computed("name || ' ' || item_no || ' ' || coalesce(specification, '')")
    )
    original_id: Mapped[int | None] = mapped_column(
        ForeignKey("spare_parts_table.id"), index=True
    )
    manufacturer_id: Mapped[int | None] = mapped_column(
        ForeignKey("manufacturers_table.id"),
    )
    item_type: Mapped[ItemType | None]
    item_relation_type: Mapped[ItemRelationType | None]
    manufacturer: Mapped["ManufacturerOrm"] = relationship(
        back_populates="products",
    )
    original: Mapped[Optional["SparePartsItemOrm"]] = relationship(
        remote_side="SparePartsItemOrm.id",
        # back_populates="analogs"
    )
    # analogs: Mapped[list["SparePartsItemOrm"]] = relationship(
    #     back_populates="original",
    # )
    __table_args__ = (
        Index("full_name_index", "full_name"),
    )

class ManufacturerOrm(Base):
    __tablename__ = 'manufacturers_table'
    id: Mapped[intpk]
    name: Mapped[str] = mapped_column(String(50), nullable=False)
    products: Mapped[list["SparePartsItemOrm"]] = relationship(
        back_populates="manufacturer",
        cascade="all, delete-orphan",
    )


