import contextlib
import io
import unittest
from unittest.mock import patch

import bug


class EmployeeManagementTests(unittest.TestCase):
    def setUp(self):
        self.original_employees = bug.employees[:]
        bug.employees[:] = [
            {"id": 101, "name": "Arun", "age": 25, "role": "Developer"},
            {"id": 102, "name": "Priya", "age": 24, "role": "Tester"},
        ]

    def tearDown(self):
        bug.employees[:] = self.original_employees

    def test_add_employee_rejects_duplicate_id(self):
        output = io.StringIO()
        with patch("builtins.input", side_effect=["101"]), contextlib.redirect_stdout(output):
            bug.add_employee()

        self.assertEqual(len(bug.employees), 2)
        self.assertIn("Employee ID already exists!", output.getvalue())

    def test_add_employee_rejects_non_positive_id_and_age(self):
        answers = ["0", "103", "Ravi", "-1", "30", "Developer"]
        with patch("builtins.input", side_effect=answers):
            bug.add_employee()

        self.assertEqual(bug.employees[-1]["id"], 103)
        self.assertEqual(bug.employees[-1]["age"], 30)

    def test_add_employee_requires_name_and_role(self):
        answers = ["103", "  ", "Ravi", "30", "", "Developer"]
        with patch("builtins.input", side_effect=answers):
            bug.add_employee()

        self.assertEqual(bug.employees[-1]["name"], "Ravi")
        self.assertEqual(bug.employees[-1]["role"], "Developer")

    def test_add_employee_retries_non_integer_input(self):
        answers = ["not-an-id", "103", "Ravi", "not-an-age", "30", "Developer"]
        output = io.StringIO()
        with patch("builtins.input", side_effect=answers), contextlib.redirect_stdout(output):
            bug.add_employee()

        self.assertEqual(bug.employees[-1]["id"], 103)
        self.assertEqual(bug.employees[-1]["age"], 30)
        self.assertEqual(output.getvalue().count("valid positive integer"), 2)

    def test_search_retries_non_integer_input(self):
        answers = ["not-an-id", "101"]
        output = io.StringIO()
        with patch("builtins.input", side_effect=answers), contextlib.redirect_stdout(output):
            bug.search_employee()

        self.assertIn("Employee found:", output.getvalue())
        self.assertEqual(output.getvalue().count("valid positive integer"), 1)

    def test_delete_retries_non_integer_input(self):
        answers = ["not-an-id", "101"]
        output = io.StringIO()
        with patch("builtins.input", side_effect=answers), contextlib.redirect_stdout(output):
            bug.delete_employee()

        self.assertEqual([employee["id"] for employee in bug.employees], [102])
        self.assertIn("Employee deleted!", output.getvalue())
        self.assertEqual(output.getvalue().count("valid positive integer"), 1)


if __name__ == "__main__":
    unittest.main()
