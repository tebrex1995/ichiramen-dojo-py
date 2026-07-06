def test_wrong_path_returns_404(page):
    response = page.request.get("/dojo/app/api/specials-does-not-exist.json")

    assert response.ok is False
    # TODO: a missing file returns Not Found. Replace 200 with the real
    #       status code for a missing resource.
    assert response.status == 200
