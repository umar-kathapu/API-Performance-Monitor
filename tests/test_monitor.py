from unittest.mock import patch, Mock
from app.monitor import monitor_api


@patch("app.monitor.requests.get")
def test_successful_api(mock_get):
    mock_response = Mock()
    mock_response.status_code = 200
    mock_response.ok = True
    mock_get.return_value = mock_response

    result = monitor_api("https://example.com")

    assert result["status_code"] == 200
    assert result["success"] is True
    assert result["error"] is None


@patch("app.monitor.requests.get")
def test_failed_api(mock_get):
    mock_response = Mock()
    mock_response.status_code = 404
    mock_response.ok = False
    mock_get.return_value = mock_response

    result = monitor_api("https://example.com")

    assert result["status_code"] == 404
    assert result["success"] is False


@patch("app.monitor.requests.get")
def test_timeout_error(mock_get):
    import requests
    mock_get.side_effect = requests.exceptions.Timeout

    result = monitor_api("https://example.com")

    assert result["success"] is False
    assert result["error"] == "Request timed out"