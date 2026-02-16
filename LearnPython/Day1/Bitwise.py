# Bitwise operators in Python (all in one example)

a = 5   # 0101 in binary
b = 3   # 0011 in binary

# Bitwise AND (&)
# 1 if both bits are 1
print(a & b)   # 1 -> 0001

# Bitwise OR (|)
# 1 if at least one bit is 1
print(a | b)   # 7 -> 0111

# Bitwise XOR (^)
# 1 if bits are different
print(a ^ b)   # 6 -> 0110

# Bitwise NOT (~)
# Flips all bits (equivalent to -(a + 1))
print(~a)      # -6

# Left shift (<<)
# Shifts bits left, adds zeros on the right
# Equivalent to multiplying by 2
print(a << 1)  # 10 -> 1010

# Right shift (>>)
# Shifts bits right
# Equivalent to integer division by 2
print(a >> 1)  # 2 -> 0010
