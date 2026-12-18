import ast

d = ast.literal_eval(input())
inverted = {value: key for key, value in d.items()}
print(inverted)
