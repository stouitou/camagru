from tests.helpers import client


def test_home(
    ) -> None:

    response = client.get(
        "/"
    )
    body = response.json()

    assert response.status_code == 200
    assert body == {
        "message": "Hello, Camagru!"
    }
