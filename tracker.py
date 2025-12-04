# Name- simer dargan 
# date- 11/29/2025
# project title- daily calorie tracker CLI

while True:

    #task 1: setup and introduction 
    print("---welcome to daily calorie tracker---")
    print()
    print(" this tools helps you log your meals, track total calories,\n comapre them with your daily limit, and save a report.\n")

    # task 2: input and Data collection
    meal_name=[]
    calorie_amount=[]

    n= int(input("enter the number of meals you ate today:"))

    for i in range(n):
        meal= input("enter meak name:")
        calorie= int(input("enter calorie amount:"))
        meal_name.append(meal)
        calorie_amount.append(calorie)

        # task 3: calorie calculation 
        total= sum(calorie_amount)
        print("the total caolorie intake is",total,sep=" ")

        avg= int(total/n)
        print("the average calories per meal is",avg,sep=" ")

        daily_limit= int(input("enter daily limit:"))

        # task 4: exceed limit warning system
        if daily_limit<total:
            print("you have exceed your daily limit.")
        else:
            print("you are within your daily limit.")
             
             # task 5: neatly formatted output
            print("meal name\tcalories")
            print("_ _ _ _ _ _ _ _ __ _ _ _ _ __  __ __ __ ")

            for i in range(len(meal_name)):
                print(f"{meal_name[i]}\t\t{calorie_amount[i]}")

                print(f"total\t\t{total}")
                print(f"average\t\t{avg}")

                # task 6 (bonus): save session log to file
                save= input("Do you want to save the report? (yes/no)").lower()

                if save=="yes":
                    import datetime as dt
                    filename = "calorie_log,txt"
                    timestamp = dt.datetime.now()

                    with open(filename,"a") as file:
                        file.write("---Daily calorie tracker log---\n")
                        file.write(f"timestamp:{timestamp}\n\n")
                        file.write("meal name\tcalories\n")
                        file.write("-------------------------------------------\n")

                        for i in range(len(meal_name)):
                            file.write(f"{meal[i]}\t\t{calorie_amount[i]}\n")

                            file. write("-------------------------------------------------\n")
                            file.write(f"total:\t\t{total}\n")
                            file.write(f"average:\t{avg}\n")

                            print(f"\nsession saved to {filename}")

                            print("\nthankyou for using the daily calorie tracker!")

                            cont= input("do you want to continue? (yes/no)").lower()

                            if cont=="no":
                                break







                        


               
              





    