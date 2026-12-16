try:

    #age = int(input("Enter age: "))
    number = int(input("Enter a number: "))
    
    result = 100//number

except ValueError:
    #print("Please enter a VALID NUMBER")
     print("Invalid input")
    
except ZeroDivisionError:
     print("Cannot divided by zero")

else:
     print("Result", result)

finally:
    print("Program completed")