import pytest

from pages.technologies import technologies

@pytest.mark.technologies
def test_technology(page):
    tech = technologies(page)
    tech.ecomdev_op_click()
    tech.mobdev_op_click()
    tech.ai_op_click()