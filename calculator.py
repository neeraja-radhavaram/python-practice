num1 = int(input("Enter a number: "))
num2 = int(input("Enter a number: "))

print("1.Addition")
print("2.Subraction")
print("3.Multiplication")
print("4.Division")
print("5.Modulo")
choice = int(input("Enter your choice 1/2/3/4/5: "))
if(choice == 1):
  print("Result: ", num1 + num2)
elif(choice == 2):
  print("Result: ", num1 - num2)
elif(choice == 3):
  print("Result: ", num1 * num2)
elif(choice == 4):
  print("Result: ", num1 / num2)
else:
  print("Result: ", num1 % num2)
