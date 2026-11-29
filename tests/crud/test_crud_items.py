from src import crud
from src.schemas import SparePartItemAddDTO


def test_crud_create_new_item(db_session):
    new_item_data = {
        "name": "Foo",
        "item_no": "Fighters"
    }
    new_item = SparePartItemAddDTO.model_validate(new_item_data)
    new_item = crud.create_new_item(session=db_session,
                                    item_create=new_item)
    assert new_item.id
  

def test_crud_search_item(db_session):
    search_text="подшипник"
    results = crud.search_item(session=db_session, search_text=search_text)
    # uncomment for search setup
    # assert results == [f"SEARCH RESULTS FOR: {search_text}",]
    assert len(results) > 0


def test_crud_get_item(db_session):
    id = 101
    result = crud.get_item(session=db_session, item_id=id)
    assert "name" in result.__dict__
    assert "item_no" in result.__dict__
    # uncomment to see result dict
    # assert result.__dict__ == {"name": "some text"}