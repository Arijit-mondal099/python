str = "ghsjubudwwkhsjb"

for c in str:
    count = str.count(c)
    if count == 1:
        print(c)
        break

# # 0 to n-1
# for i in range(len(str)-1):
#     count = 0
#     # 1 to n
#     for j in range(i+1, len(str)):
#         # check is same char
#         if str[i] == str[j]:
#             count += 1
#         # check count, save ans and break
#         if count > 0:
#             ans = str[i]
#             break
#     # Break look if we got ans
#     if count > 0:
#         break

# print(ans)
