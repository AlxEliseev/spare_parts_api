from sqlalchemy.orm import Session
from sqlalchemy import select, func, and_
from sqlalchemy.orm import aliased
from src.schemas import (
    SparePartItemAddDTO,
    SparePartItemDTO,
    SparePartItemRelDTO,
    ManufacturerAddDTO,
    ManufacturerDTO
)
from src.models import SparePartsItemOrm, ManufacturerOrm

SIMILARITY_THRESHOLD = 0.3
MAX_SEARCH_RESULTS = 10

def create_new_item(*, session: Session, item_create: SparePartItemAddDTO) -> SparePartItemDTO:
    item_obj = SparePartsItemOrm(**item_create.model_dump())
    session.add(item_obj)
    session.commit()
    session.refresh(item_obj)
    return SparePartItemDTO.model_validate(item_obj)

def search_item(*, session: Session, search_text: str) -> list[SparePartItemDTO]:
    stmt = (
        select(SparePartsItemOrm)
        .where(
            func.similarity(SparePartsItemOrm.full_name, search_text) > SIMILARITY_THRESHOLD
        )
        .order_by(
            func.similarity(SparePartsItemOrm.full_name, search_text).desc()
        ).limit(MAX_SEARCH_RESULTS)
    )
    res = session.execute(stmt)
    items = res.scalars().all()
    items = [SparePartItemDTO.model_validate(item) for item in items]
    return items

def get_item(*, session: Session, item_id: int):
    stmt = select(SparePartsItemOrm).filter(SparePartsItemOrm.id == item_id)
    item = session.execute(stmt).scalar_one_or_none()
    return item

def get_analogs(*, session: Session, item_id: int):
    spt = aliased(SparePartsItemOrm, name="spt")
    target = aliased(SparePartsItemOrm, name="target")
    stmt = (
        select(spt)
        .join(target, spt.original_id == target.original_id)
        .where(
            and_(target.id == item_id,
                target.id != spt.original_id
                )
        )
    )
        
    items = session.execute(stmt).scalars().all()
    return items

def create_new_manufacturer(*, session: Session, manufacturer_create: ManufacturerAddDTO) -> ManufacturerDTO:
    manufacturer_obj = ManufacturerOrm(**manufacturer_create.model_dump())
    session.add(manufacturer_obj)
    session.commit()
    session.refresh(manufacturer_obj)
    return ManufacturerDTO.model_validate(manufacturer_obj)