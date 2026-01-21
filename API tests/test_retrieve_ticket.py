import allure
import pytest
import requests
import logging

logger = logging.getLogger()
logger.setLevel(logging.INFO)

@allure.title("GET request")
@allure.description("testing fetching a specific ticket")
@pytest.mark.regressiontest
def test_retrieve_ticket(test_creation_ticket):
    logger.info("Testing retrival of a specific ticket")

    ticket_ID = test_creation_ticket

    logger.info(f"Ticket ID is {ticket_ID}")

    response = requests.request(
        method = 'GET',
        url = f'https://testlabapi-app.blackisland-48565c0f.southafricanorth.azurecontainerapps.io/v1/tickets/{ticket_ID}',
    )

    assert response.status_code == 200, "API Call failed"

    if response.status_code != 200:
        logger.error(f"Status code received--> {response.status_code}")
    else:
        logger.info(f"Status code received--> {response.status_code}")

    print(f"Ticket {test_creation_ticket} retrieved successfully")