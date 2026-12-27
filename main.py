import os

LINE = "Bloom garlic, ginger and chilli oil in the bowl, whisk in miso, soy and hot dashi, add noodles boiled 90 seconds, then top with a 6½-minute egg, spring onion, nori and sesame."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
print(LINE)
