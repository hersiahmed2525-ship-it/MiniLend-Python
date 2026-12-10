from minilend_python.models.owner import Owner

def test_owner_name():
    owner = Owner("Hersi")

    assert owner.name == "Hersi"