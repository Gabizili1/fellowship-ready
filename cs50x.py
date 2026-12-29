
try:
    passenger_count = int(input("Enter passenger count:"))
    fare_per_passenger = int(input("Enter fare per passenger:"))
    


    if passenger_count >= 1 and fare_per_passenger >=1:
         print("Valid")
         total_fare = fare_per_passenger * passenger_count
             
         print(f"Your total transport fare is ₦{total_fare}")
             
    else:
         print("Invalid passenger count or fare per person")


         
except ValueError:
    print("Invalid input. Enter a whole number.")


