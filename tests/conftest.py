import os

import pytest

# Demo mode skips the scheduler and every Route 53 / certbot call.
os.environ["PROVIDER"] = "demo"

from app.app import app as flask_app  # noqa: E402


@pytest.fixture
def client():
    flask_app.config.update(TESTING=True)
    with flask_app.test_client() as client:
        yield client
