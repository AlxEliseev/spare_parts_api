from src import crud
from src.schemas import SparePartItemAddDTO
from src.scripts.csv_loaders import load_spare_parts_from_csv

def test_create_new_item(db_session):
    new_item_data = {
        "name": "Foo",
        "item_no": "Fighters"
    }
    new_item = SparePartItemAddDTO.model_validate(new_item_data)
    new_item = crud.create_new_item(session=db_session,
                                    item_create=new_item)
    assert new_item.id

def test_search_item(db_session):
    import os
    from pathlib import Path
    base_dir = Path(os.path.abspath(__file__)).parent.parent
    file_path = base_dir / "test_items.csv"
    load_spare_parts_from_csv(str(file_path), db_session)
    results = crud.search_item(session=db_session, search_text='рукав 4655А-1-50-40-1.0')
    # uncomment for search setup
    #assert results == ["search", "results"]
    assert len(results) > 0