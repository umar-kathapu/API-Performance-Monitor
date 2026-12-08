import time
import requests
from datetime import datetime


def monitor_api(url, timeout=10):
    start_time = time.perf_counter()

    result = {
        "url": url,
        "method": "GET",
        "status_code": None,
        "response_time": None,
        "success": False,
        "error": None,
        "checked_at": datetime.now().isoformat()
    }

    try:
        response = requests.get(url, timeout=timeout)

        end_time = time.perf_counter()

        result["status_code"] = response.status_code
        result["response_time"] = round(
            (end_time - start_time) * 1000, 2
        )
        result["success"] = response.ok

    except requests.exceptions.Timeout:
        result["error"] = "Request timed out"

    except requests.exceptions.ConnectionError:
        result["error"] = "Connection failed"

    except requests.exceptions.RequestException as error:
        result["error"] = str(error)

    finally:
        if result["response_time"] is None:
            end_time = time.perf_counter()
            result["response_time"] = round(
                (end_time - start_time) * 1000, 2
            )

    return result