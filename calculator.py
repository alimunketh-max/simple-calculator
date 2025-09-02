while True:
    expr = input("Enter an expression (or type exit to quit): ")
    if expr.lower() == "exit": break
    print("Result:", eval(expr.replace("^", "**")))
