ENTRY = "After a hundred drizzles saving your white shoes, blazer, and iced latte, I took the storm as my first approved sick day—you just never signed the form."

assert len(ENTRY) <= 160
print(ENTRY)

try:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
except OSError:
    pass
