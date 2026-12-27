# Dict 

d1 = dict()
d2 = {}

d3 = dict(frist="arijit", last="mondal", username="arijitm717")
d4 = { "frist": "arijit", "last": "mondal", "username": "arijitm717" }

# add item
d2["address"] = "west belgal"
d2["pin"] = "742133"
d2["ph"] = "0123456789"

# delete item
del d2["ph"]

keys = d3.keys()
values = d3.values()
items = d3.items()

d4 = d3.copy()
d5 = d3.fromkeys(d4, "oops") # {'frist': 'oops', 'last': 'oops', 'username': 'oops'}
d6 = d3.popitem()
d7 = d3.get("frist", "n/a")
