import allure
import requests
import pytest
import logging

logger = logging.getLogger()
logger.setLevel(logging.INFO)


@allure.title("POST request")
@allure.description("testing creation of a ticket but left out request body to test validation")
@pytest.mark.xfail(reason="Missing request body")
@pytest.mark.regressiontest
def test_negative_creation():
    logger.info("Testing negative creation of a ticket Started")

    response = requests.request(
        method='POST',
        url='https://testlabapi-app.blackisland-48565c0f.southafricanorth.azurecontainerapps.io/v1/tickets',
    )
    assert response.status_code == 201, "API call failed"

    if response.status_code != 201:
        logger.error(f"Status code received--> {response.status_code}")
    else:
        logger.info(f"Status code received--> {response.status_code}")
