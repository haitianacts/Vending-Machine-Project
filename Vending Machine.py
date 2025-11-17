class Beverage:
    def __init__(self, name, price):
        self.name = name
        self.price = price


class VendingMachine:
    def __init__(self):
        self.beverages = [
            Beverage("Coke", 1.50),
            Beverage("Sprite", 1.25),
            Beverage("Fanta", 1.30),
            Beverage("Water", 1.00),
            Beverage("Gatorade", 2.00),
            Beverage("Iced Tea", 1.75)
        ]

    def display_menu(self):
        print("\n--- VENDING MACHINE ---")
        for i, drink in enumerate(self.beverages):
            print(f"{i + 1}. {drink.name} - ${drink.price:.2f}")

    def vend_item(self):
        self.display_menu()

        # Select beverage
        choice = input("\nSelect a beverage (1-6): ")

        # Validate choice
        if not choice.isdigit() or not (1 <= int(choice) <= 6):
            print("Invalid selection. Please choose a number 1–6.")
            return

        drink = self.beverages[int(choice) - 1]
        print(f"\nYou selected: {drink.name} (${drink.price:.2f})")

        # Insert money
        money = 0.0
        while money < drink.price:
            inserted = input(f"Insert money (${drink.price - money:.2f} left): ")

            try:
                inserted = float(inserted)
                if inserted <= 0:
                    print("Please insert a valid amount.")
                    continue
                money += inserted
            except ValueError:
                print("Invalid input. Please enter a number.")

        # Calculate change
        change = money - drink.price
        print("\nVending your drink...")
        print(f"Enjoy your {drink.name}!")

        if change > 0:
            print(f"Your change is: ${change:.2f}")

    def run(self):
        print("Welcome to the Vending Machine!")
        while True:
            self.vend_item()
            print("\n-------------------------------")


# Run the vending machine
machine = VendingMachine()
machine.run()