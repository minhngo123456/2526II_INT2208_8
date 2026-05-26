import unittest
def loan_approval(age, income, credit_score, employment):
    if not isinstance(age, int) or age < 18 or age > 65:
        return "Invalid Input"
    if not isinstance(income, float) or income < 5.0 or income > 500.0:
        return "Invalid Input"
    if not isinstance(credit_score, int) or credit_score < 300 or credit_score > 850:
        return "Invalid Input"
    if employment not in ["C", "F"]:
        return "Invalid Input"

    if 300 <= credit_score <= 500:
        risk = "High"
    elif 501 <= credit_score <= 700:
        risk = "Medium"
    else:
        risk = "Low"

    if risk == "High":
        return "REJECT"

    if income < 15.0:
        if employment == "F" or risk == "Medium":
            return "REJECT"
        if employment == "C" and risk == "Low":
            return "MANUAL REVIEW"

    if income >= 15.0:
        if employment == "C":
            return "APPROVE"
        if employment == "F":
            return "MANUAL REVIEW"


class TestLoanApproval(unittest.TestCase):

    def test_invalid_inputs(self):
        # Lỗi biến age
        self.assertEqual(loan_approval(17, 100.0, 600, "C"), "Invalid Input")  # TC_01: Biên dưới
        self.assertEqual(loan_approval(66, 100.0, 600, "C"), "Invalid Input")  # TC_02: Biên trên

        # Lỗi biến income
        self.assertEqual(loan_approval(30, 4.9, 600, "C"), "Invalid Input")  # TC_03: Biên dưới
        self.assertEqual(loan_approval(30, 500.1, 600, "C"), "Invalid Input")  # TC_04: Biên trên

        # Lỗi biến credit_score
        self.assertEqual(loan_approval(30, 100.0, 299, "C"), "Invalid Input")  # TC_05: Biên dưới
        self.assertEqual(loan_approval(30, 100.0, 851, "C"), "Invalid Input")  # TC_06: Biên trên

        # Lỗi biến employment
        self.assertEqual(loan_approval(30, 100.0, 600, "J"), "Invalid Input")  # TC_07: Sai miền giá trị

    def test_business_logic_reject(self):
        # Rule 1: High Risk luôn bị REJECT
        self.assertEqual(loan_approval(18, 5.0, 300, "F"), "REJECT")  # TC_08
        self.assertEqual(loan_approval(65, 500.0, 500, "C"), "REJECT")  # TC_09

        # Rule 2: Thu nhập < 15 & Medium Risk -> REJECT
        self.assertEqual(loan_approval(30, 14.9, 501, "C"), "REJECT")  # TC_10

        # Rule 3: Thu nhập < 15 & Freelance -> REJECT
        self.assertEqual(loan_approval(40, 10.0, 701, "F"), "REJECT")  # TC_11

    def test_business_logic_manual_review(self):
        # Rule 4: Thu nhập < 15, Low Risk, Contract -> MANUAL REVIEW
        self.assertEqual(loan_approval(40, 14.9, 850, "C"), "MANUAL REVIEW")  # TC_12

        # Rule 6: Thu nhập >= 15, Not High Risk, Freelance -> MANUAL REVIEW
        self.assertEqual(loan_approval(50, 500.0, 750, "F"), "MANUAL REVIEW")  # TC_14

    def test_business_logic_approve(self):
        # Rule 5: Thu nhập >= 15, Not High Risk, Contract -> APPROVE
        self.assertEqual(loan_approval(50, 15.0, 700, "C"), "APPROVE")  # TC_13

if __name__ == '__main__':
    unittest.main()