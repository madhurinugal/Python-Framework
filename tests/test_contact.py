import pytest

from pages.contact import contact

@pytest.mark.contact
def test_contact(page):
    cont = contact(page)
    cont.contact_fill()