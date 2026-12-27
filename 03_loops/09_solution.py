items = ["orange", "mango", "banana", "orange", "apple"]

set_map = set()

for item in items:
    if item in set_map:
        print(item)
        break
    set_map.add(item)


# items.sort()

# for i in range(0, len(items)-1):
#     count = 0
#     for j in range(i+1, len(items)):
#         if items[i] == items[j]:
#             count += 1
#         if count > 0:
#             print(items[i])
#             break
#     if count > 0:
#         break

# for item in items:
#     if items.count(item) > 1:
#         print(item)
#         break
