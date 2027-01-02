

#Practise
#For a transport-fare calculator, list the inputs, expected output and three rules, including what should happen with an invalid passenger count.

#Knowledge check
#For a calculator, what are the inputs and outputs?
#Why is -2 passengers not a normal input?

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


#Pseudocode that produces the correct result for both examples.
while True:
    try:
        study_time = int(input("Enter study time:"))
        target_time = int(input("Enter target time:"))

        if study_time >= 0 and target_time >= 0:
            print("Valid hours")

            if study_time >= target_time:
                print("Target reached")
            else:
                print("Target not reached")

            break

        else:
            print("Enter non-negative numbers.")

    except ValueError:
        print("Enter a whole number.")


#Study-Progress Tracker

      # Study-Progress Tracker

learners = [
    {
        "id": 1,
        "name": "Gabriel",
        "target_minutes": 120,
        "sessions": []
    }
]

print(learners[0].get("name"))

learners[0]["sessions"].append(60) #adds a new study session

print(learners[0]["sessions"])

learners[0]["sessions"].append(45)
print(learners[0]["sessions"])

total_minutes = sum(learners[0]["sessions"]) # calculates the total of values in a list.
print(total_minutes)


target = learners[0]["target_minutes"]

if total_minutes < target:
    remaining_minutes = target - total_minutes
else:
    remaining_minutes = 0

if total_minutes > target:
    extra_minutes = total_minutes - target
else:
    extra_minutes = 0

progress = (total_minutes / target) * 100
print(f"Study progress: {progress}%")