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

    def to_dict(self):
        return {
            "customer_type": "privat",
            "customer_id": self.customer_id,
            "name": self.name,
            "email": self.email,
            "city": self.city,
            "personal_id": self.personal_id,
            "org_number": "",
        }


class CompanyCustomer(Customer):
    def __init__(self, customer_id, name, email, city, org_number):
        super().__init__(customer_id, name, email, city)
        self.org_number = org_number

    def label(self):
        return "Företagskund"

    def to_dict(self):
        return {
            "customer_type": "företag",
            "customer_id": self.customer_id,
            "name": self.name,
            "email": self.email,
            "city": self.city,
            "personal_id": "",
            "org_number": self.org_number,
        }
