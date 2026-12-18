text = input().lower()
vowels_set = set('aeiou')
counts = {'vowels': 0, 'consonants': 0}

for char in text:
  if char.isalpha():
    if char in vowels_set:
      counts['vowels'] += 1
    else:
      counts['consonants'] += 1

print(counts)
