# Simple text input logger (Colab-compatible)

log_file = "key_log.txt"

print("=== Simple Input Logger ===")
print("Type anything and press Enter.")
print("Type 'exit' to stop.\n")

while True:
    text = input("Input: ")

    if text.lower() == "exit":
        break

    with open(log_file, "a") as f:
        f.write(text + "\n")

    print("Saved!")

print("\nFinal log content:\n")
with open(log_file, "r") as f:
    print(f.read())

print("\nFile saved as key_log.txt")