import pytest

from pages.verticals import verticals

@pytest.mark.verticals
def test_trading(page):
    tr = verticals(page)
    tr.trading_op_click()
    tr.retail_op_click()
    tr.healthcare_op_click()
    tr.fintech_op_click()
    tr.customapp_op_click()

