import pytest
from ..methods import Methods
from ..generators import generate_courier_body


@pytest.fixture(scope="function")
def courier_data_creation_and_clean_up():
    courier_body = generate_courier_body()
    yield courier_body
    courier_id = Methods.get_courier_id_by_data(
        login=courier_body["login"],
        password=courier_body["password"]
    ).json().get("id")
    Methods.delete_courier(courier_id)


@pytest.fixture(scope="function")
def courier_creation_and_clean_up(courier_data_creation_and_clean_up):
    courier_body = courier_data_creation_and_clean_up
    Methods.create_courier(body=courier_body)
    login_body = {
        "login": courier_body["login"], "password": courier_body["password"]
    }
    return login_body