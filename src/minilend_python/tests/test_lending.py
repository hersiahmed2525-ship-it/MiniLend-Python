from minilend_python.models.person import Person

class Owner(Person):
    def __init__(self, name: str, phone: str = "") -> None:
        super().__init__(name, phone)

def test_owner_name():
    owner = Owner("Hersi")

    assert owner.name == "Hersi"