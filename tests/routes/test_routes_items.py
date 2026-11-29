from fastapi import status


def test_route_search_item(test_client):
    # rv = test_client.get("/api/items/search", params={"search_text": "металлорукав"})
    rv = test_client.get("/api/items/search?search_text=металлорукав")
    assert rv.status_code == status.HTTP_200_OK
    assert "items" in rv.json()

def test_route_get_item(test_client):
    id = 102
    rv = test_client.get(f"/api/items/{id}")
    assert rv.status_code == status.HTTP_200_OK
    assert "name" in rv.json()