import pytest

from pages.blog import blog

@pytest.mark.blog
def test_blog(page):
    blo = blog(page)
    blo.blog_op_click()
   

