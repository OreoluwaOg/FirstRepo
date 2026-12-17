import pytest
from paginator import Paginator
from math import ceil

#  python -m pytest FirstRepo/Tests/test_paginator.py
@pytest.fixture
def paginator(mock_client):
    client = mock_client
    return Paginator(client,limit=2)

def test_current(paginator,mock_client):
    paginator.current()
    mock_client.getPage.assert_called_once_with(offset = 0, limit = 2)
    assert paginator.total == mock_client.getPage()["count"]
    assert paginator.max_page == 3
    assert paginator.current_page == 1

@pytest.mark.parametrize("offset",[4,5,2])
def test_nextPage(offset,paginator):
    paginator.offset = offset
    x= paginator.nextPage()
    if (offset + paginator.limit >= paginator.total):
        assert x == False
    else:
        assert x == True

@pytest.mark.parametrize("offset",[0,-1,2])
def test_prevPage(offset,paginator):
    paginator.offset = offset
    x= paginator.prevPage()
    if (offset - paginator.limit < 0):
        assert x == False
    else:
        assert x == True

@pytest.mark.parametrize("page",[0,2,3,4])
def test_go_to_page(page,paginator):
    x = paginator.goToPage(page)
    if not (0 < page <= paginator.max_page):
        assert x == False
    else:
        assert x == True
