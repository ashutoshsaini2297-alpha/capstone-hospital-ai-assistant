import unittest
from demo import answer

class AssistantSmokeTests(unittest.TestCase):
    def test_registration_question_uses_policy(self):
        result = answer("When is outpatient registration open?")
        self.assertIn("Monday to Saturday", result)
        self.assertIn("registration_policy.md", result)

    def test_appointment_question_uses_policy(self):
        result = answer("What documents should I bring for a new appointment?")
        self.assertIn("appointment confirmation", result)
        self.assertIn("appointment_policy.md", result)

    def test_unanswerable_question_abstains(self):
        result = answer("What is the hospital's cafeteria menu?")
        self.assertIn("cannot find sufficient support", result)

if __name__ == "__main__":
    unittest.main()
