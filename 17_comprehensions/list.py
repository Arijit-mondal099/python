menu_items = [
    "Masala Chai",
    "Iced Lemon Tea",
    "Green Tea",
    "Iced Peach Tea",
    "Ginger chai"
]

filtered_menu_items = [item for item in menu_items if "Iced" in item]
result = [item if "Iced" in item else "N/A" for item in menu_items]

print(filtered_menu_items)
print(result)
