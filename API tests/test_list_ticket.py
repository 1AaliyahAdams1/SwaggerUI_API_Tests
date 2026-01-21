import allure
import pytest
import requests
import logging

logger = logging.getLogger()
logger.setLevel(logging.INFO)


@allure.title("GET request")
@allure.description("testing retrieving list of tickets")
@pytest.mark.regressiontest
def test_list_ticket():
    logger.info("Testing retrieving list of all tickets Started")


    response = requests.request(
        method="GET",
        url="https://testlabapi-app.blackisland-48565c0f.southafricanorth.azurecontainerapps.io/v1/tickets"
    )


    assert response.status_code == 200, "API call failed"

    if response.status_code != 200:
        logger.error(f"Status code received--> {response.status_code}")
    else:
        logger.info(f"Status code received--> {response.status_code}")

    print("Tickets list returned successfully")
