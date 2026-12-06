import time


def test_the_ledger_settles_within_its_window():
    # The lab's image of a slow integration test (CASE-14b): it takes longer than the one minute that the repository gives its missions
    time.sleep(90)
    assert True
