import sys

# Sum of squares of the even integers. Parsing dominates, so the
# whole input is split once and mapped through int in C speed.
total = 0
for token in sys.stdin.buffer.read().split():
    n = int(token)
    if n & 1 == 0:
        total += n * n
print(total)
