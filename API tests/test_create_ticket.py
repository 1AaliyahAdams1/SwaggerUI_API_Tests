import allure
import pytest
import requests
import logging

logger = logging.getLogger()
logger.setLevel(logging.INFO)

@allure.title("POST request")
@allure.description("testing creation of a ticket")
@pytest.mark.smoketest
def test_creation_ticket():

    logger.info("Testing creation of ticket Started")

    request_json = {
        "title": "string",
        "description": "string",
        "priority": "low",
        "assignee": "string"
    }

    logger.info(f"request_json: {request_json}")


    response = requests.request(
        method='POST',
        url='https://testlabapi-app.blackisland-48565c0f.southafricanorth.azurecontainerapps.io/v1/tickets',
        json=request_json
    )

    print(response.json())
    assert response.status_code == 201, "API call failed"

    if response.status_code != 201:
        logger.error(f"Status code received--> {response.status_code}")
    else:
        logger.info(f"Status code received--> {response.status_code}")

    print("Ticket created successfully")