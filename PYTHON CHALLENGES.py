# Q1 TroTro Fare Calculator

route = input("Enter your route (Accra-Madina / Accra-Kasoa / Accra-Tema): ")
passengers = int(input("How many passengers are boarding? "))

if route.lower() == "accra-madina":
    fare = 5
elif route.lower() == "accra-kasoa":
    fare = 10
elif route.lower() == "accra-tema":
    fare = 8
else:
    print("Invalid route entered.")
    fare = 0

total = fare * passengers

print("\n--- Fare Details ---")
print("Route:", route)
print("Passengers:", passengers)
print("Fare per passenger: GHS", fare)
print("Total fare: GHS", total)



# Q2 WAEC Grading System

score = int(input("Enter student's score (0-100): "))

if score < 0 or score > 100:
    print("Invalid score. Please enter a value between 0 and 100.")
elif score >= 80:
    print("Grade: A")
elif score >= 70:
    print("Grade: B")
elif score >= 60:
    print("Grade: C")
elif score >= 50:
    print("Grade: D")
elif score >= 40:
    print("Grade: E")
else:
    print("Grade: F")


#Q3 Cocoa Farm Yield Estimator

bags = int(input("Enter number of cocoa bags harvested: "))

# price per bag
amount = bags * 850

# bonus check
if bags > 100:
    amount = amount + 2000

print("\n--- Income Details ---")
print("Bags harvested:", bags)
print("Total income: GHS", amount)



# Q4Market Women's Loan Tracker

savings = {
    'Akosua': 200,
    'Ama': 150,
    'Adwoa': 300
}


print("--- Current Savings ---")
for name, amount in savings.items():
    print(name, ":", amount)


woman = input("\nEnter the woman's name to update: ")
amount = int(input("Enter the new savings amount: "))

savings[woman] = amount


print("\n--- Updated Savings ---")
print(savings)




# Q5 MTN Mobile Money Transaction

amount = float(input("Enter the amount you want to send: "))


if amount <= 100:
    charge = 2
elif amount <= 500:
    charge = 5
else:
    charge = 10


final_amount = amount - charge

print("\n--- MoMo Transaction Summary ---")
print("Amount entered: GHS", amount)
print("Transaction charge: GHS", charge)
print("Amount receiver gets: GHS", final_amount)





#Q6 EC Voting Eligibility System

name = input("Enter your name: ")
age = int(input("Enter your age: "))
nationality = input("Enter your nationality: ")

# Check eligibility
if age >= 18 and nationality.lower() == "ghanaian":
    print(f"\n{name}, you are Eligible to vote.")
else:
    print(f"\n{name}, you are Not Eligible to vote.")






    # Q7Fuel Station Calculator (GOIL)

    price_per_litre = 12.50

    litres = float(input("Enter number of litres you want to buy: "))

    # Calculate total
    total_cost = litres * price_per_litre

    # Apply 5% discount if litres > 50
    if litres > 50:
        discount = total_cost * 0.05
        total_cost = total_cost - discount
    else:
        discount = 0

    print("\n--- Fuel Purchase Summary ---")
    print("Litres bought:", litres)
    print("Discount applied: GHS", round(discount, 2))
    print("Total cost to pay: GHS", round(total_cost, 2))






# Q8Ghana Premier League Points Table

teams = [
    {"name": "Kotoko", "points": 25},
    {"name": "Hearts", "points": 23},
    {"name": "Aduana Stars", "points": 18}
]


print("--- Current League Table ---")
for team in teams:
    print(team["name"], ":", team["points"], "points")


team_name = input("\nEnter the team name you want to update: ")
new_points = int(input("Enter the new points: "))


for team in teams:
    if team["name"].lower() == team_name.lower():
        team["points"] = new_points
        break

# 3. Display updated tableprint("\n--- Updated League Table ---")
for team in teams:
    print(team["name"], ":", team["points"], "points")
