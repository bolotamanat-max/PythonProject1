text = input()
freq = {}

for char in text:
  freq[char] = freq.get(char, 0) + 1

for char in text:
  if freq[char] == 1:
    print(char)
    break
