import pytest

from pages.portfolio import portfo

@pytest.mark.portfolio
def test_portfolio(page):
    port = portfo(page)
    port.portfolio_op_click()
   

