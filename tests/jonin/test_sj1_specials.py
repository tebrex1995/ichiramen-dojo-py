def test_specials_endpoint_returns_the_menu(page):
    # TODO: send a GET to the specials endpoint. Replace this WRONG path
    #       with the real one: "/dojo/app/api/specials.json"
    response = page.request.get("/dojo/app/api/menu.json")

    assert response.ok
    assert response.status == 200

    body = response.json()
    assert body["restaurant"] == "IchiRamen"

    names = [special["name"] for special in body["specials"]]
    assert "Miso Ramen" in names
    assert len(body["specials"]) == 4
