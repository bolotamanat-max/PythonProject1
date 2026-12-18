import ast

line = input()
# Разделяем строку по границе между словарями '} {'
part1, part2 = line.split('} {')
d1 = ast.literal_eval(part1 + '}')
d2 = ast.literal_eval('{' + part2)

merged = d1.copy()
merged.update(d2)
print(merged)
