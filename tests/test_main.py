from main import greet


def test_greet():
    assert greet("Developer") == (
        "Hello, Developer! Welcome to QualityGuard."
    )