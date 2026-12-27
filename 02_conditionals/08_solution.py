# Problem: Check if a password is "Weak", "Medium", or "Strong". Criteria: < 6 chars (Weak), 6-10 chars (Medium), >10 chars (Strong).

if length := len(input("Enter your password: ")) < 6:
    print("Weak")
elif length < 10:
    print("Medium")
else:
    print("Strong")
