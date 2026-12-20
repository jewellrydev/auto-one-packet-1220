import os

LINE = "Spoon over mayu, ramen-shop black garlic oil—4 sliced cloves fried low in 3 tbsp oil for 8 minutes to mahogany—for a smoky, bitter-sweet gloss clinging to springy noodle strands."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w") as f:
    f.write(LINE + "\n")
print(LINE)
print(len(LINE))
