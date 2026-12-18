from customer import PrivateCustomer, CompanyCustomer, DuplicateCustomerError
from register import CustomerRegister

FILE_PATH = "Data/customers.csv"
JSON_PATH = "Data/customers.json"

register = CustomerRegister()

while True:
    print("1. Lägg till kund")
    print("2. Ta bort kund")
    print("3. Sök på namn")
    print("4. Lista alla")
    print("5. Spara till fil")
    print("6. Läs in från fil")
    print("7. Spara till JSON")
    print("8. Läs in från JSON")
    print("9. Filtrera på stad och typ")
    print("0. Avsluta")
    choice = input("Val: ").strip()

    if choice == "1":
        customer_type = input("Typ (privat/företag): ").strip()
        customer_id = input("Kund-id: ").strip()
        name = input("Namn: ")
        email = input("E-post: ")
        city = input("Stad: ")
        try:
            if customer_type == "privat":
                personal_id = input("Personnummer: ")
                register.add(PrivateCustomer(customer_id, name, email, city, personal_id))
            elif customer_type == "företag":
                org_number = input("Organisationsnummer: ")
                register.add(CompanyCustomer(customer_id, name, email, city, org_number))
            else:
                print("Ogiltig typ.")
        except ValueError as error:
            print(error)
        except DuplicateCustomerError as error:
            print(error)

    elif choice == "2":
        customer_id = input("Kund-id att ta bort: ").strip()
        register.remove(customer_id)

    elif choice == "3":
        text = input("Sök på namn: ")
        results = register.find_by_name(text)
        for customer in results:
            print(customer)

    elif choice == "4":
        for customer in register.list_all():
            print(customer)

    elif choice == "5":
        register.save(FILE_PATH)

    elif choice == "6":
        register.load(FILE_PATH)

    elif choice == "7":
        register.save_json(JSON_PATH)

    elif choice == "8":
        register.load_json(JSON_PATH)

    elif choice == "9":
        city = input("Stad: ")
        label = input("Typ (Privatkund/Företagskund): ")
        for customer in register.filter_by_city_and_type(city, label):
            print(customer)

    elif choice == "0":
        print("Hej då!")
        break

    else:
        print("Ogiltigt val.")