import os

line = "My router said it needed space, so it moved to a network with less emotional baggage."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w") as f:
    f.write(line + "\n")
print(line)





