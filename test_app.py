from app import add, health_status


def test_add():
    assert add(2, 3) == 5


def test_health_status():
    assert health_status()["status"] == "ok"
