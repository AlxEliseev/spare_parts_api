from pydantic import BaseModel, ConfigDict
from src.models import ItemType, ItemRelationType

class SparePartItemAddDTO(BaseModel):
    name: str
    item_no: str
    specification: str | None = None
    item_type: ItemType | None =  None
    item_relation_type: ItemRelationType | None = None
    original_id: int | None = None
    manufacturer_id: int | None = None

class SparePartItemDTO(SparePartItemAddDTO):
    id: int
    model_config = ConfigDict(from_attributes=True)

class ManufacturerAddDTO(BaseModel):
    name: str

class ManufacturerDTO(ManufacturerAddDTO):
    id: int
    model_config = ConfigDict(from_attributes=True)

class SparePartItemRelDTO(SparePartItemDTO):
    manufacturer: ManufacturerDTO | None
    original: SparePartItemDTO | None
    analogs: list[SparePartItemDTO]

class ManufacturerRelDTO(ManufacturerDTO):
    products: list[SparePartItemDTO]

class ItemsSearchResultsSchema(BaseModel):
    items: list[SparePartItemDTO]