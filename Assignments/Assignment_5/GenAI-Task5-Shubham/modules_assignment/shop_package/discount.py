def apply_discount(price,percent):
    return f"discounted price : {price-((price*percent)/100)}"

def flat_discount(price):
    return f"amount after flat discount : {price-50}"