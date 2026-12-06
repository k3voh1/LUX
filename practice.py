boda_trip_cost = 150

print(f"The cost of three trips is KES {boda_trip_cost * 3} ")

bill_cost = 2350
cost_per_person =  bill_cost / 4
print(f"KES {cost_per_person}")

cost_per_person =  bill_cost // 4
print(f"KES {cost_per_person}")

cost_left =  bill_cost % 4
print(f"KES {cost_left}")

chapatis = 47
chapatis_per_bag = 6
num_of_bags = chapatis // chapatis_per_bag
print(f"Bags: {num_of_bags}")
chapatis_left = chapatis % chapatis_per_bag
print(f"Chapatis left: {chapatis_left}")

class_duration = 135
hours = class_duration // 60
minutes = class_duration % 60

print(f"Class duration: {hours} hours, {minutes} minutes")

result = 10 + 4 * 2 ** 2
print(f"The result is {result}")

result = (10 + 4) * 2 ** 2
print(f"The result is {result}")

# In the second arithmetic we have brackets which take precedence as per BODMAS rule

# -----------------------------------------------------------------------------------------
# SECTION C

name = " kAMAU wanjiru "
print(f"Lenght before: {len(name)}")

name = name.strip().title()
print(f"{name}")
print(f"Length after: {len(name)}")

email = "Amina.Otieno@LuxDevHQ.com"
email = email.strip().lower()
print(email.endswith(".com"))
print(email.find("@"))
print(email[:12])


sentence = "python is fun and python is powerful"
print(sentence.count("python"))
sentence = sentence.replace("python", "Python")
sentence = sentence.split(" ")
print(sentence)
print(len(sentence))


phone = "0712 345 678"
phone = phone.strip().replace(" ", "")
print(phone.isdigit())
phone = phone.replace("0", "+254")
print(phone)

words = ["data", "engineering", "cohort", "9"]
words = "-".join(words)
print(words)

# ---------------------------------------------------------------------
# SECTION D
# mpesa_message = ("QK7H2X9 Confirmed. Ksh1,250.00 sent to JOHN KAMAU 0712345678 on 2/12/26 at 7:15 PM."
#                  " New M-PESA balance is Ksh3,480.50. Transaction cost, Ksh13.00.")

mpesa_message = input("Please enter your mpesa message: ")

print(mpesa_message)

first_space = mpesa_message.find(" ")
transaction_code = mpesa_message[:first_space]

print(transaction_code)

first_amount_start = mpesa_message.find("Ksh") + len("Ksh")
first_amount_end = mpesa_message.find("sent to")
amount_sent_string = mpesa_message[first_amount_start:first_amount_end]
amount_sent_int = float(amount_sent_string.strip().replace(",", ""))
print(amount_sent_int)


name_start = mpesa_message.find("sent to ") + len("sent to ")
name_end = mpesa_message.find(" 0")
print(name_start, name_end)
recipient_name = mpesa_message[name_start:name_end].title()
print(recipient_name)


balance_start = mpesa_message.find("balance is ") + len("balance is ")
balance_end = mpesa_message.find(". Transaction cost")
new_balance = float(mpesa_message[balance_start:balance_end].strip().replace(",", "").replace("Ksh",""))
print(new_balance)

transaction_cost_start = mpesa_message.find("cost,") + len("cost,")
transaction_cost = float(mpesa_message[transaction_cost_start:-1].strip().replace(",", "").replace("Ksh",""))
print(transaction_cost)

balance_before = new_balance + transaction_cost + amount_sent_int
print(balance_before)

transaction_cost_percentage = round(transaction_cost / amount_sent_int, 2)
print(transaction_cost_percentage)

print(f"Code: {transaction_code}\n"
      f"Sent to: {recipient_name}\n"
      f"Amount: {amount_sent_int}\n"
      f"Cost: {transaction_cost}, ({transaction_cost_percentage}%)\n"
      f"Before: {balance_before}\n"
      f"After: {new_balance}\n")
# print(mpesa_message.find("1,250.00"))
# sent_amount = mpesa_message[22:30]
# print(sent_amount)
# sent_amount = float(sent_amount.replace(",", ""))
# print(sent_amount, type(sent_amount))
#
# print(mpesa_message.find("JOHN"))
# recipient_name = mpesa_message[39:49].title()
# print(recipient_name)
#
# print(mpesa_message.find("Ksh3,480.50."))
# print(mpesa_message.find("Ksh3,480.50."))
# print(mpesa_message[49:])