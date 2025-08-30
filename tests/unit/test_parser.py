from pathlib import Path
from app.source.yelp.parser import parse_list

def test_parse_list_fixture():
    # Put a small real Yelp HTML into tests/fixtures/search.html
    fixture = Path("tests/fixtures/search.html")
    if not fixture.exists():
        # Skip if no fixture; you can add a real snapshot later
        return
    html = fixture.read_text(encoding="utf-8")
    items = parse_list(html)
    assert isinstance(items, list)
