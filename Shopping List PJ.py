# ── FILE HANDLING — Shopping List ───────────────────────────────────────────
# Topics: open() | file modes r/w/a | read() | readlines() | write() | close()


# ── PART 1: Write your shopping list to a file ─────────────────────────────────
# 'w' mode creates the file if it does not exist.
# If the file already exists, 'w' wipes the old content and starts fresh.
file = open("shopping-list.txt", "w")
file.write("1. Shoes\n")
file.write("2. Clothes\n")
file.write("3. Games\n")
file.close()                            # always close after writing
print("Shopping list saved to shopping-list.txt!")


# ── PART 2: Read the full file ────────────────────────────────────────────────
# 'r' mode opens the file for reading only.
# read() returns the entire content as one big string.
file = open("shopping-list.txt", "r")
content = file.read()
print("\n=== My Shopping List ===")
print(content)
file.close()


# ── PART 3: Count the items ───────────────────────────────────────────────────
# readlines() returns a list — one item per line.
# len() counts how many lines (items) are in the file.
file = open("Shopping-list.txt", "r")
lines = file.readlines()
print(f"You have {len(lines)} items on your shopping list.")
file.close()


# ── PART 4: Add more items — append mode ─────────────────────────────────────
# 'a' mode opens the file and moves to the END.
# write() now adds new content AFTER the existing content — nothing is deleted.
file = open("shopping-list.txt", "a")
file.write("4. Drone\n")
file.write("5. PS5\n")
file.close()
print("\n2 more items added!")


# ── PART 5: Read the updated file ────────────────────────────────────────────
# Open in 'r' mode again to confirm the new items are saved.
file = open("shopping-list.txt", "r")
print("\n=== Updated shopping List ===")
print(file.read())
file.close()
