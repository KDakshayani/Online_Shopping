from Online_Shopping import check_return_eligibility

def test_return_within_7_days():
    assert check_return_eligibility(5) == "Eligible for Return"

def test_return_on_7th_day():
    assert check_return_eligibility(7) == "Eligible for Return"

def test_return_after_7_days():
    assert check_return_eligibility(8) == "Not Eligible for Return"

def test_return_on_day_0():
    assert check_return_eligibility(0) == "Eligible for Return"

def test_negative_days():
    assert check_return_eligibility(-1) == "Not Eligible for Return"
