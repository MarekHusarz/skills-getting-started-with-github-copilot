from pathlib import Path
import sys

from fastapi.testclient import TestClient

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import app as app_module


def test_get_spain_cities_returns_seville():
    # Arrange
    client = TestClient(app_module.app)
    country = "Spain"

    # Act
    response = client.get(f"/countries/{country}/cities")

    # Assert
    assert response.status_code == 200
    payload = response.json()
    assert payload["country"].lower() == country.lower()
    assert payload["cities"] == ["Seville"]
