import pytest

from pages.footer import footer

@pytest.mark.footer
def test_wd(page):
    wd_obj= footer(page)
    wd_obj.footer_op1()


@pytest.mark.footer
def test_uiux(page):
    uiux_obj = footer(page)
    uiux_obj.footer_op2()

@pytest.mark.footer
def test_ad(page):
    ad_obj = footer(page)
    ad_obj.footer_op3()


@pytest.mark.footer
def test_gd(page):
    gd_obj = footer(page)
    gd_obj.footer_op4()
    


@pytest.mark.footer
def test_social(page):
    social_obj = footer(page)
    social_obj.footer_social()


