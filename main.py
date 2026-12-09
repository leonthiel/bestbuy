import products
import store


def show_all_products(store_obj: store.Store):
    print("------")
    active_products = store_obj.get_all_products()
    for index, product in enumerate(active_products, start=1):
        print(f"{index}. ", end="")
        product.show()
    print("------")


def make_order(store_obj: store.Store):
    show_all_products(store_obj)
    print("When you want to finish order, enter empty text.")

    active_products = store_obj.get_all_products()
    shopping_list = []

    while True:
        product_choice = input("Which product # do you want? ").strip()
        if product_choice == "":
            break

        amount_choice = input("What amount do you want? ").strip()
        if amount_choice == "":
            break

        try:
            product_index = int(product_choice) - 1
            amount = int(amount_choice)

            if product_index < 0 or product_index >= len(active_products):
                print("Error: Invalid product number!")
                continue

            if amount <= 0:
                print("Error: Amount must be greater than 0!")
                continue

            if amount > active_products[product_index].quantity:
                print("Error: Amount must be less than the product quantity!")
                continue

            shopping_list.append((active_products[product_index], amount))
            active_products[product_index].quantity -= amount
            print("Product added to list!\n")

        except ValueError:
            print("Error: Please enter valid numbers!")

    if shopping_list:
        try:
            total_cost = store_obj.order(shopping_list)
            print("********")
            print(f"Order made! Total payment: ${total_cost}")
        except Exception as error:
            print(f"Error while processing order: {error}")


def start(store_obj: store.Store):
    while True:
        print("\n   Store Menu")
        print("   ----------")
        print("1. List all products in store")
        print("2. Show total amount in store")
        print("3. Make an order")
        print("4. Quit")

        choice = input("Please choose a number: ").strip()

        if choice == "1":
            show_all_products(store_obj)
        elif choice == "2":
            print(f"Total of {store_obj.get_total_quantity()} items in store")
        elif choice == "3":
            make_order(store_obj)
        elif choice == "4":
            break
        else:
            print("Error with your choice! Try again!")


def main():
    # setup initial stock of inventory
    product_list = [
        products.Product("MacBook Air M2", price=1450, quantity=100),
        products.Product("Bose QuietComfort Earbuds", price=250, quantity=500),
        products.Product("Google Pixel 7", price=500, quantity=250)
    ]
    best_buy = store.Store(product_list)
    start(best_buy)


if __name__ == "__main__":
    main()