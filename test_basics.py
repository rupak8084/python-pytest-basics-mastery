import pytest

# Level 1
def test_multiplication():
    assert 10 * 10 == 100
    assert 10 * 10 != 99


# Level 2
name = "QA Automation Engineer"

def test_string_search():
    assert "QA" in name
    assert "Developer" not in name
    assert len(name) > 0


# Level 3 
users = ["Rupak", "Alice", "Bob"]

def test_list_integrity():
    assert "Rupak" in users[0]
    assert len(users) == 3
    assert "Charlie" not in users


# Level 4 
user = {"id": 1, "name": "Rupak", "role": "QA"}

def test_dict_keys():
    assert "id" in user
    assert user["role"] == "QA"
    assert "password" not in user


# Level 5

def test_division_error():
    with pytest.raises(ZeroDivisionError):
        (10 / 0)