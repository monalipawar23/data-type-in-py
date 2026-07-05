try:
    x=int(input("Ente a num :"))
    y = 10/x
except ValueError:
    print("Please enter valid num")

except ZeroDivisionError:
    print("Division by zero is not allowed")
finally:
    print("always run 2")