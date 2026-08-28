from tests.helpers import client, get_connection


def test_stickers_visualisation_success() -> None:

    response = client.get(
        url="/stickers"
    )
    assert response.status_code == 200

    body = response.json()
    assert len(body) == 3
    assert body[0]["filename"] == "mustache.png"
    assert body[1]["filename"] == "party_hat.png"
    assert body[2]["filename"] == "sunglasses.png"


def test_stickers_visualisation_empty() -> None:

    with get_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute("""
                DELETE FROM stickers
            """)

    response = client.get(
        url="/stickers"
    )
    assert response.status_code == 200
    assert response.json() == []
