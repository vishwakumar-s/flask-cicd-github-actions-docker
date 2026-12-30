import pytest
from flaskr.app import app, first_primes


@pytest.fixture
def client():
    return app.test_client()


def test_home(client):
    assert b"Flask delivery demo" in client.get("/").data


def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json == {"status": "ok"}


def test_json(client):
    assert client.get("/json/").json == {"hello": "world"}


@pytest.mark.parametrize("name", ["", "Vishwa", "random"])
def test_greeting(client, name):
    response = client.get("/hello/" + name)
    assert response.status_code == 200
    assert b"Hello " in response.data
    if name != "random":
        assert (name or "Anonymous").encode() in response.data


def test_escape(client):
    assert b"&lt;b&gt;" in client.get("/hello/%3Cb%3E").data


def test_primes(client):
    assert b"[2, 3, 5, 7, 11]" in client.get("/primes/5").data


def test_limit(client):
    assert first_primes(1000)[-1] == 7919
    assert client.get("/primes/1001").status_code == 400
