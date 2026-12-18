word_to_num = {
    'zero': 0,
    'one': 1,
    'two': 2,
    'three': 3,
    'four': 4,
    'five': 5,
    'six': 6,
    'seven': 7,
    'eight': 8,
    'nine': 9,
}

tokens = input().split()
total = 0

for token in tokens:
  if token in word_to_num:
    total += word_to_num[token]

print(total)
