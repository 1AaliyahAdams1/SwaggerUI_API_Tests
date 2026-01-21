import requests
import pytest


@pytest.fixture
def test_creation_ticket():
    request_json = {
        "title": "string",
        "description": "string",
        "priority": "low",
        "assignee": "string"
    }

    response = requests.request(
        method='POST',
        url='https://testlabapi-app.blackisland-48565c0f.southafricanorth.azurecontainerapps.io/v1/tickets',
        json=request_json
    )

    print(response.json())
    assert response.status_code == 201, "API call failed"
    print("Ticket created successfully")

    ticketID = response.json()['id']
    print("Ticket ID retrieved successfully")
    return ticketID
