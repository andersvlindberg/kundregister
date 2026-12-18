class DuplicateCustomerError(Exception):
    """Kastas när ett kund-id redan finns i registret."""

    def __init__(self, customer_id):
        self.customer_id = customer_id
        super().__init__(f"Kunden {customer_id} finns redan.")


class Customer:
    def __init__(self, customer_id, name, email, city):
        self.customer_id = customer_id
        self.name = name
        self.email = email
        self.city = city

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        text = value.strip() if isinstance(value, str) else ""
        if not text:
            raise ValueError("Namnet får inte vara tomt.")
        self._name = text

    @property
    def email(self):
        return self._email

    @email.setter
    def email(self, value):
        text = value.strip() if isinstance(value, str) else ""
        if text.count("@") != 1 or text.startswith("@") or text.endswith("@"):
            raise ValueError(f"Ogiltig e-post: {value!r}")
        self._email = text

    def label(self):
        return "Kund"

    def __str__(self):
        return f"{self.label()}: {self.name} ({self.city})"


class PrivateCustomer(Customer):
    def __init__(self, customer_id, name, email, city, personal_id):
        super().__init__(customer_id, name, email, city)
        self.personal_id = personal_id

    def label(self):
        return "Privatkund"


class CompanyCustomer(Customer):
    def __init__(self, customer_id, name, email, city, org_number):
        super().__init__(customer_id, name, email, city)
        self.org_number = org_number

    def label(self):
        return "Företagskund"


if __name__ == "__main__":
    anna = Customer("C001", "Anna Holm", "anna@exempel.se", "Malmö")
    print(anna)

    try:
        Customer("C011", "", "maja@exempel.se", "Västerås")
    except ValueError as error:
        print(error)

    try:
        Customer("C012", "Kustlinjen AB", "kustlinjen.se", "Kalmar")
    except ValueError as error:
        print(error)

    privat = PrivateCustomer("C003", "Erik Lundgren", "erik.lundgren@exempel.se", "Stockholm", "19850312-0003")
    foretag = CompanyCustomer("C004", "Bergvik Bygg AB", "info@bergvikbygg.se", "Stockholm", "556100-0004")
    print(privat)
    print(foretag)
