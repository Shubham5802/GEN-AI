def calculate_total(prices):
    tot_amount=0
    for price in prices:
        tot_amount+=price
    return tot_amount

def apply_tax(amount):
    return amount+(amount*0.05)