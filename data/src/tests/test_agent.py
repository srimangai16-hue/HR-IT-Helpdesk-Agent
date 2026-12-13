
import unittest
from src.agent import get_response


class TestHelpdeskAgent(unittest.TestCase):

    def test_leave_policy(self):
        response = get_response("What is the leave policy?")
        self.assertIn("Leave approval", response)

    def test_payroll(self):
        response = get_response("I need my payslip")
        self.assertIn("payroll team", response)

    def test_password_reset(self):
        response = get_response("How can I reset my password?")
        self.assertIn("password reset portal", response)

    def test_wifi(self):
        response = get_response("My WiFi is not working")
        self.assertIn("Wi-Fi", response)

    def test_unknown_question(self):
        response = get_response("Tell me about gardening")
        self.assertIn("could not find", response)


if __name__ == "__main__":
    unittest.main()
