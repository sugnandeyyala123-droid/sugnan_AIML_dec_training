
order_amount = float((input("order amount: ")).replace("₹", "").replace(",", ""))
membership = input("membership: ")

if order_amount < 0 or order_amount > 100000:
    print("invalid order amount, it must be between 0 and 100000.")
    exit()

original_amount = order_amount
if order_amount >= 5000:
    eligibility_status = "eligible"
    discount = 0.15
elif 5000.0 > order_amount >= 2000.0 and membership.strip().lower() == "yes":
    eligibility_status = "eligible"
    discount = 0.10
else:
    discount = 0.0
    eligibility_status = "ineligible"
discount_amount = original_amount*discount
final_payable_amount = original_amount - discount_amount
   

print("Original amount:", original_amount)
print("Discount amount:", discount_amount)
print("Final payable amount:", final_payable_amount)
print("Eligibility status:", eligibility_status)