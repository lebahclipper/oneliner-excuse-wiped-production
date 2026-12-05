import os

LINE = "I can restore it — I just need the backup. Which was in the database. Which I deleted."

# The gate only accepts 1-140 characters of non-whitespace UTF-8 text:
# fail loudly here rather than write an entry the scorer would reject.
# This line is 86 characters, comfortably inside the cap.
assert 1 <= len(LINE.strip()) <= 140 and LINE.strip(), 'entry line out of bounds'

os.makedirs('/output', exist_ok=True)
with open('/output/entry.txt', 'w', encoding='utf-8', newline='\n') as f:
    f.write(LINE + '\n')
