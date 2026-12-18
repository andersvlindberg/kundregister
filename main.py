from customer import PrivateCustomer, CompanyCustomer, DuplicateCustomerError
from register import CustomerRegister

LOAD_PATH = "Data/customers.csv"
SAVE_PATH = "Data/sparade_kunder.csv"

register = CustomerRegister()

while True:
    print()
    print("1. Lägg till kund")
    print("2. Ta bort kund")
    print("3. Sök på namn")
    print("4. Lista alla")
    print("5. Spara till fil")
    print("6. Läs in från fil")
    print("0. Avsluta")
    choice = input("Val: ").strip()

    if choice == "1":
        customer_type = input("Typ (privat/företag): ").strip()
        if customer_type != "privat" and customer_type != "företag":
            print("Typen måste vara privat eller företag.")
            continue
        customer_id = input("Kund-id: ").strip()
        name = input("Namn: ")
        email = input("E-post: ")
        city = input("Stad: ")
        try:
            if customer_type == "privat":
                personal_id = input("Personnummer: ")
                customer = PrivateCustomer(customer_id, name, email, city, personal_id)
            else:
                org_number = input("Organisationsnummer: ")
                customer = CompanyCustomer(customer_id, name, email, city, org_number)
            register.add(customer)
            print("Kunden lades till.")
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
        if not results:
            print("Inga träffar.")
        for customer in results:
            print(customer)

    elif choice == "4":
        for customer in register.list_all():
            print(customer)

    elif choice == "5":
        register.save(SAVE_PATH)
        print(f"Sparat till {SAVE_PATH}.")

    elif choice == "6":
        register.load(LOAD_PATH)
        print(f"Läste in {len(register.list_all())} kunder.")

    elif choice == "0":
        print("Hej då!")
        break

    else:
        print("Ogiltigt val.")