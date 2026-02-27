import pytest
from selenium import webdriver


@pytest.fixture
def browser():
    driver = webdriver.Firefox()
    yield driver
    driver.quit()


@pytest.mark.django_db(transaction=True)
def test_can_start_a_poll(browser):
    browser.get(f"http://localhost:8000/polls/")

    assert "polls" in browser.page_source

    pytest.fail("Finish the test!")
