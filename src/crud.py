from sqlalchemy.orm import Session
from sqlalchemy import select, func
from src.schemas import (
    SparePartItemAddDTO,
    SparePartItemDTO,
    SparePartItemRelDTO,
    ManufacturerAddDTO,
    ManufacturerDTO
)
from src.models import SparePartsItemOrm, ManufacturerOrm

SIMILARITY_THRESHOLD = 0.3

def create_new_item(*, session: Session, item_create: SparePartItemAddDTO) -> SparePartItemDTO:
    item_obj = SparePartsItemOrm(**item_create.model_dump())
    session.add(item_obj)
    session.commit()
    session.refresh(item_obj)
    return SparePartItemDTO.model_validate(item_obj)

def search_item(*, session: Session, search_text: str) -> list[SparePartItemRelDTO]:
    stmt = (
        select(SparePartsItemOrm)
        .where(
            func.similarity(SparePartsItemOrm.full_name, search_text) > SIMILARITY_THRESHOLD
        )
        .order_by(
            func.similarity(SparePartsItemOrm.full_name, search_text).desc()
        )
    )
    res = session.execute(stmt)
    items = res.scalars().all()
    items = [SparePartItemRelDTO.model_validate(item) for item in items]
    return list(items)

def create_new_manufacturer(*, session: Session, manufacturer_create: ManufacturerAddDTO) -> ManufacturerDTO:
    manufacturer_obj = ManufacturerOrm(**manufacturer_create.model_dump())
    session.add(manufacturer_obj)
    session.commit()
    session.refresh(manufacturer_obj)
    return ManufacturerDTO.model_validate(manufacturer_obj)