def get_menu_option():
    return input("Option: ")

def get_conversion_input():
    source_currency = input("Source Currency: ").upper()
    target_currency = input("Target Currency: ").upper()
    amount = float(input("Amount: "))
    
    if amount < 0:
        raise ValueError("Amount cannot be negative.")
    
    return source_currency, target_currency, amount