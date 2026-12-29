# project_2 :-
# Logic Box:-
# code is on this concept:-

#i>   Pattern Genrate
#ii>  Even / Odd
#iii> Prime / Not Prime
#iv>  Total / Sum
#v>   Average
#vi>  Maximum
#vii> Minimum

print("Welcome to the pattern genrate and number analyzer!")
print("select an option:-")
print("1. Genrate a Pattern")
print("2. Analyze a range of number")
print("3. Exit")

choice=int(input("Enter your choice :-"))

if choice == 1:
    
    "1. Pattern Genrate:-"

    rows =int(input("enter number of rows: "))
    for i in range(1, rows + 1):
      for j in range (i):
         print("*", end="")
      print()
    
elif choice == 2:
    
    "2. Analyze a range of number:-"

    Start=int(input("Enter the Start of the range: "))
    End=int(input("Enter the End of the range: "))

    Total=0

    for number in range(Start,End + 1):
      if number%2==0:
         print("Even number",number)
      else:
         print("Odd number",number)
      Total=Total+number
    print("Sum of all given number :-",Total)    

elif choice == 3:
    "3. Exit"
    print("exiting the code. Goodbye!")

else:
    print("Invalid choice!")











    
