n = int(input())
data = {}

for _ in range(n):
  parts = input().split(' ', 1)
  key = parts[0]
  val = parts[1] if len(parts) > 1 else ''

  if val == 'NONE':
    data[key] = None
  else:
    data[key] = val

print(data)

cleaned = {k: v for k, v in data.items() if v is not None and v != ''}
print(cleaned)
