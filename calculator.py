def calculate(expression):

    try:

        expression = expression.replace(
            "plus",
            "+"
        )

        expression = expression.replace(
            "minus",
            "-"
        )

        expression = expression.replace(
            "into",
            "*"
        )

        expression = expression.replace(
            "multiply by",
            "*"
        )

        expression = expression.replace(
            "divided by",
            "/"
        )

        result = eval(expression)

        return f"The answer is {result}"

    except:

        return "Sorry, calculation failed."