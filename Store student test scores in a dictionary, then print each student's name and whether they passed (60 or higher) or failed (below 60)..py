students = {}

while True:
  try:
    line = input().strip()
    if not line:
      break
    name, score = line.split()
    students[name] = int(score)
  except EOFError:
    break

print(students)
for name, score in students.items():
  status = 'Pass' if score >= 60 else 'Fail'
  print(f'{name}: {status}')
