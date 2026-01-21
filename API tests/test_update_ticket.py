import allure
import pytest
import requests
import logging

logger = logging.getLogger()
logger.setLevel(logging.INFO)

@allure.title("PUT request")
@allure.description("testing updating a ticket")
@pytest.mark.regressiontest
def test_update_ticket(test_creation_ticket):
    logger.info("Testing updating a ticket Started")

    request_json = {
        "title": "new title",
        "description": "new description",
        "priority": "low",
        "assignee": "new assignee",
    }

    logger.info(f"request_json: {request_json}")

    response = requests.request(
        method="PUT",
        url=f"https://testlabapi-app.blackisland-48565c0f.southafricanorth.azurecontainerapps.io/v1/tickets/{test_creation_ticket}",
        json=request_json,
    )

    assert response.status_code == 200, "API call failed"

    if response.status_code != 200:
        logger.error(f"Status code received--> {response.status_code}")
    else:
        logger.info(f"Status code received--> {response.status_code}")

    print("Ticket updated successfully")
