import allure
import pytest
import requests
import logging

logger = logging.getLogger()
logger.setLevel(logging.INFO)

@allure.title("Service health request")
@allure.description("testing the service health")
@pytest.mark.smoketest
def test_service_health():
    logger.info("Service Health check Started")

    response = requests.request(
        method="GET",
        url="https://testlabapi-app.blackisland-48565c0f.southafricanorth.azurecontainerapps.io/v1/health",
    )

    assert response.status_code == 200, "API call failed"

    if response.status_code != 200:
        logger.error(f"Status code received--> {response.status_code}")
    else:
        logger.info(f"Status code received--> {response.status_code}")

    print("Service Health check passed")