import re
while True:
    user_input = input("You:")
    if "what is the sum of" in user_input.lower():
         numbers = [float(n) for n in re.findall(r"-?\d+(?:\.\d+)?", user_input)]

         if numbers:
            print(f"Bot: The sum is {sum(numbers):g}")
         else:
            print("Bot: Which numbers should I add?")
    elif "what is the product of" in  user_input.lower():
        numbers = [float(n) for n in re.findall(r"-?\d+(?:\.\d+)?", user_input)]

        if numbers:
            product = 1
            for num in numbers:
                product *= num
            print(f"Bot: The product is {product:g}")
        else:
            print("Bot: Which numbers should I multiply?")     
    elif "what is the difference of" in user_input.lower():
        numbers = [float(n) for n in re.findall(r"-?\d+(?:\.\d+)?", user_input)]

        if len(numbers) >= 2:
            difference = numbers[0]
            for num in numbers[1:]:
                difference -= num
            print(f"Bot: The difference is {difference:g}")
        else:
            print("Bot: Please provide at least two numbers to calculate the difference.")
    elif "what is the quotient of" in user_input.lower():
        numbers = [float(n) for n in re.findall(r"-?\d+(?:\.\d+)?", user_input)]

        if len(numbers) >= 2:
            quotient = numbers[0]
            for num in numbers[1:]:
                if num == 0:
                    print("Bot: Division by zero is not allowed.")
                    break
                quotient /= num
            else:
                print(f"Bot: The quotient is {quotient:g}")
        else:
            print("Bot: Please provide at least two numbers to calculate the quotient.")                   
    elif "what is the square root of" in  user_input.lower():
        numbers = [float(n) for n in re.findall(r"-?\d+(?:\.\d+)?", user_input)]

        if numbers:
            square_root = numbers[0] ** 0.5
            print(f"Bot: The square root is {square_root:g}")
        else:
            print("Bot: Please provide a number to calculate the square root.")
    elif "what is the power of" in user_input.lower():
        numbers = [float(n) for n in re.findall(r"-?\d+(?:\.\d+)?", user_input)]

        if len(numbers) >= 2:
            power = numbers[0] ** numbers[1]
            print(f"Bot: The result is {power:g}")
        else:
            print("Bot: Please provide a base and an exponent to calculate the power.")
    else:
        print("Bot: I am sorry, I did not understand")        