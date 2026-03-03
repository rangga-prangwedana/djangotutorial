from django.test import TestCase

# Create your tests here.
class PollPageTest(TestCase):
    def test_poll_page_response_hello(self):
        response = self.client.get("/polls/")
        self.assertContains(response, "polls")
