import csv
import json

from customer import PrivateCustomer, CompanyCustomer, DuplicateCustomerError

COLUMNS = ["customer_type", "customer_id", "name", "email", "city", "personal_id", "org_number"]


class CustomerRegister:
    """Komposition: registret äger kunderna."""
    def __init__(self):
        self._customers = []

    def add(self, customer):
        for existing in self._customers:
            if existing.customer_id == customer.customer_id:
                raise DuplicateCustomerError(customer.customer_id)
        self._customers.append(customer)

    def remove(self, customer_id):
        for customer in self._customers:
            if customer.customer_id == customer_id:
                self._customers.remove(customer)
                return
        print(f"Ingen kund med id {customer_id}.")

    def find_by_name(self, text):
        return [c for c in self._customers if text.lower() in c.name.lower()]

    def list_all(self):
        return list(self._customers)

    def save(self, path):
        try:
            with open(path, "w", encoding="utf-8", newline="") as file:
                writer = csv.DictWriter(file, fieldnames=COLUMNS)
                writer.writeheader()
                for customer in self._customers:
                    writer.writerow(customer.to_dict())
        except OSError as error:
            print(f"Kunde inte spara filen: {error}")

    def load(self, path):
        """Läser CSV. Ogiltiga rader hoppas över."""
        try:
            with open(path, encoding="utf-8", newline="") as file:
                reader = csv.reader(file)
                next(reader)
                for row in reader:
                    try:
                        if row[0] == "privat":
                            customer = PrivateCustomer(row[1], row[2], row[3], row[4], row[5])
                        elif row[0] == "företag":
                            customer = CompanyCustomer(row[1], row[2], row[3], row[4], row[6])
                        self.add(customer)
                    except ValueError as error:
                        print(f"{row[1]} hoppades över: {error}")
        except FileNotFoundError:
            print(f"Filen {path} finns inte.")

    def save_json(self, path):
        try:
            with open(path, "w", encoding="utf-8") as file:
                json.dump([c.to_dict() for c in self._customers], file, ensure_ascii=False, indent=2)
        except OSError as error:
            print(f"Kunde inte spara filen: {error}")

    def load_json(self, path):
        try:
            with open(path, encoding="utf-8") as file:
                rows = json.load(file)
            for row in rows:
                if row["customer_type"] == "privat":
                    self.add(PrivateCustomer(row["customer_id"], row["name"], row["email"], row["city"], row["personal_id"]))
                elif row["customer_type"] == "företag":
                    self.add(CompanyCustomer(row["customer_id"], row["name"], row["email"], row["city"], row["org_number"]))
        except FileNotFoundError:
            print(f"Filen {path} finns inte.")

    def filter_by_city_and_type(self, city, label):
        return [c for c in self._customers if c.city == city and c.label() == label]
