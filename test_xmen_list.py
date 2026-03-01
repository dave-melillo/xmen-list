from xmen_list import build_xmen_list, get_by_role

def test_build_list():
    xmen = build_xmen_list()
    assert len(xmen) == 13
    assert xmen[0]["name"] == "Gambit"

def test_get_by_role():
    xmen = build_xmen_list()
    coders = get_by_role(xmen, "Coder")
    assert len(coders) == 3
    assert any(m["name"] == "Wolverine" for m in coders)

def test_has_all_roles():
    xmen = build_xmen_list()
    roles = set(m["role"] for m in xmen)
    assert "Orchestrator" in roles
    assert "Researcher" in roles
    assert "Coder" in roles
    assert "Validator" in roles
