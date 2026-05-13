# Star Pyramid Pattern

n = 5  # Number of rows

# Loop through each row
for i in range(1, n + 1):
    # Print spaces for alignment
    print(" " * (n - i), end="")
    
    # Print stars
    print("* " * i)
