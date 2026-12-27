str = "hello"
rev_str = ""

# start fron n-1, to end -1, and step with -1
for i in range(len(str)-1, -1, -1):
    rev_str += str[i]

print(rev_str)
