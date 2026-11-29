from typing import Annotated
from fastapi import APIRouter, Depends,  Query, Path
from sqlalchemy.orm import Session

from src.database import get_session
import src.crud as crud
from src.schemas import ItemsSearchResultsSchema, SparePartItemRelDTO

router = APIRouter(
    prefix="/api/items",
    tags=["items"],
)

@router.get(
    "/search",
    response_model=ItemsSearchResultsSchema
)
def search_item(
        search_text: Annotated[str, Query()],
        session: Session = Depends(get_session)
        ):
    items = crud.search_item(session=session, search_text=search_text)
    return ItemsSearchResultsSchema(items=items)

@router.get(
    "/{item_id}",
    response_model=SparePartItemRelDTO
)
def get_item(
        item_id: Annotated[int, Path()],
        session: Session = Depends(get_session)
):
    item = crud.get_item(session=session, item_id=item_id)
    return item

@router.get(
    "/{item_id}/analogs",
    response_model=SparePartItemRelDTO
)
def get_item_analogs(
        item_id: Annotated[int, Path()],
        session: Session = Depends(get_session)
):
    item = crud.get_item(session=session, item_id=item_id)
    analogs = crud.get_analogs(session=session, item_id=item_id)
    item.analogs = analogs
    return item

@router.post(
    "/new"
)
def create_item():
    pass

@router.patch(
    "/{id}/original"
)
def set_original():
    pass
