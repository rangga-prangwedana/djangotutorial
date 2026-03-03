import pytest
from selenium import webdriver


@pytest.fixture
def browser():
    driver = webdriver.Firefox()
    yield driver
    driver.quit()


@pytest.mark.django_db(transaction=True)
def test_can_start_a_poll(browser, live_server):
    browser.get(f"{live_server.url}/polls/")

    assert "Hello, world. You're at the polls index." in browser.page_source

    #pytest.fail("Finish the test!")
