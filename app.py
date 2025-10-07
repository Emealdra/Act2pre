from controller.rates import Rates
from view.menu import display_menu
from view.input_handler import get_menu_option, get_conversion_input

rates = Rates()

while True:

    display_menu()

    option = get_menu_option()
    if option == "1":
        rates.display_rates()
    elif option == "2":
        try:
            rates.convert_rates(*get_conversion_input())
        except Exception:
            print("\nInvalid Input. Please enter a valid currency and amount.")

    else:
        break
