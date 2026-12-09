
import json
import re


def convert_txt_to_json(input_file, output_file):
    items = {}

    with open(input_file, "r", encoding="utf-8") as file:
        content = file.read()

    # Split the text into individual item entries
    entries = re.split(r"\n\s*\n", content.strip())

    for entry in entries:
        item_data = {}
        item_name = None

        # Process each line in the entry
        for line in entry.strip().splitlines():
            if ":" not in line:
                continue

            key, value = line.split(":", 1)

            key = key.strip()
            value = value.strip()

            if key == "item":
                item_name = value

            elif key in ("rarity", "tool"):
                item_data[key] = value

            elif key in ("base", "focus") or re.fullmatch(r"item\d+", key):
                # Remove spaces after the comma
                item_data[key] = re.sub(r",\s*", ",", value)

        # Add the item to the final dictionary
        if item_name:
            items[item_name] = item_data

    # Write the JSON output
    with open(output_file, "w", encoding="utf-8") as file:
        json.dump(items, file, indent=4, ensure_ascii=False)

    print(f"Successfully converted {len(items)} items!")
    print(f"Output saved to: {output_file}")


if __name__ == "__main__":
    input_file = "items.txt"
    output_file = "items.json"

    convert_txt_to_json(input_file, output_file)
