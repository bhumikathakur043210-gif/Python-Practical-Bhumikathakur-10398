import math

history = []

while True:
    print("1.Add 2.Subtract 3.Multiply 4.Divide")
    print("5.Sqrt 6.Log 7.History 0.Exit")

    ch = int(input("Choice: "))

    if ch == 0:
        break
    elif ch == 7:
        print(history)
        continue

    try:
        a = float(input("Enter number: "))

        if ch == 5:
            ans = math.sqrt(a)
        elif ch == 6:
            ans = math.log(a)
        else:
            b = float(input("Enter second number: "))
            if ch == 1:
                ans = a + b
            elif ch == 2:
                ans = a - b
            elif ch == 3:
                ans = a * b
            elif ch == 4:
                ans = a / b
            else:
                print("Invalid choice")
                continue

        print("Answer:", ans)
        history.append(ans)

    except Exception as e:
        print("Error:", e)
    finally:
        print("Calculation completed")