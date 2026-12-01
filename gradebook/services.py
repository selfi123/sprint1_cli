import logging
from typing import Any
import requests

logger = logging.getLogger(__name__)
API_URL = "https://jsonplaceholder.typicode.com/users/{trainee_id}"


def fetch(trainee_id: int) -> dict[str, Any] | None:
    try:
        resp = requests.get(API_URL.format(trainee_id=trainee_id), timeout=5)
        resp.raise_for_status()
        data: dict[str, Any] = resp.json()
        return data
    except requests.Timeout:
        logger.warning("Request timed out for trainee %s", trainee_id)
    except requests.ConnectionError:
        logger.warning("Connection failed for trainee %s", trainee_id)
    except requests.HTTPError as err:
        logger.warning("HTTP error for trainee %s: %s", trainee_id, err)
    except requests.RequestException as err:
        logger.warning("Unexpected request error: %s", err)
    return None