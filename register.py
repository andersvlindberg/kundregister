import csv

from customer import PrivateCustomer, CompanyCustomer, DuplicateCustomerError

COLUMNS = ["customer_type", "customer_id", "name", "email", "city", "personal_id", "org_number"]


class CustomerRegister:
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
                        else:
                            print(f"{row[1]} hoppades över: okänd kundtyp {row[0]}")
                            continue
                        self.add(customer)
                    except (ValueError, DuplicateCustomerError) as error:
                        print(f"{row[1]} hoppades över: {error}")
        except FileNotFoundError:
            print(f"Filen {path} finns inte.")
