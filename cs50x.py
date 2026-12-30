

while True:
    try:
        passenger_count = int(input("Enter passenger count:"))

        if passenger_count >= 1:
            print("Valid passenger count")
            break
        else:
             print("Invalid passenger count")
    except ValueError:
        print("Enter a whole number.")

while True:
     try:
          fare_per_passenger = int(input("Enter fare per person:"))

          if fare_per_passenger >=1:
               print("Valid fare per passenger")
               
               break
          else:
               print("Invalid fare per passenger")
     except ValueError:
         print("Enter a whole number")

total_fare = fare_per_passenger * passenger_count
print(f"Your total transport fare is ₦{total_fare}")