import sys

def check_return_eligibility(days):
    if days <= 7 and days >= 0:
        return "Eligible for Return"
    else:
        return "Not Eligible for Return"

if __name__ == "__main__":
    name = sys.argv[1]
    product = sys.argv[2]
    days = int(sys.argv[3])

    status = check_return_eligibility(days)

    print("Customer Name:", name)
    print("Product Name:", product)
    print("Days Since Delivery:", days)
    print("Return Status:", status)
