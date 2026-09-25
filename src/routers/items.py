from fastapi import APIRouter

router = APIRouter(
    prefix="/api/items",
    tags=["items"],
)

@router.get(
    "/{id}"
)
def get_item():
    pass

@router.get(
    "/search"
)
def search_item():
    pass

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
