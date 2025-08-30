from app.source.yelp.builder import build_search_url

def test_build_search_url_basic():
    url = build_search_url("dentist", "Berlin", start=0)
    assert "yelp.com/search" in url
    assert "find_desc=dentist" in url
    assert "find_loc=Berlin" in url
    assert "start=0" in url
