import json
import urllib.parse
import os

# Config
vault_name = "🔧物流行业技术方案"
json_path = r"c:\Users\ryshi\.trae\行政助理\logistics-tech-landscape-v2\data\landscape.json"
js_path = r"c:\Users\ryshi\.trae\行政助理\logistics-tech-landscape-v2\data\data.js"

print(f"Reading {json_path}...")
with open(json_path, 'r', encoding='utf-8') as f:
    data = json.load(f)

print(f"Processing {len(data)} items...")
count = 0
for item in data:
    # Reconstruct path based on category and name
    # Note: 'category' in scan_obsidian.py was derived from folder structure
    # category = folder_name (e.g. "Level1/Level2") or "Uncategorized"
    
    name = item.get('name', '')
    category = item.get('category', 'Uncategorized')
    
    # Construct relative path in vault
    if category and category != 'Uncategorized':
        # Ensure forward slashes
        category = category.replace('\\', '/')
        rel_path = f"{category}/{name}"
    else:
        rel_path = name

    # URL Encode components
    encoded_vault = urllib.parse.quote(vault_name)
    encoded_path = urllib.parse.quote(rel_path)
    
    # Construct robust Obsidian URI
    # using 'file' parameter with relative path is usually supported and safer than just name
    # But 'path' parameter is strictly for paths. Let's try 'file' first as it's more flexible.
    # Actually, let's use the 'path' parameter if we are sure about the path, but 'file' is fine.
    # Let's stick to what the user had but ENCODE the vault name properly.
    
    # Link format: obsidian://open?vault=ENCODED_VAULT&file=ENCODED_PATH
    new_link = f"obsidian://open?vault={encoded_vault}&file={encoded_path}"
    
    item['link'] = new_link
    count += 1

print(f"Updated {count} links.")

# Save back to JSON
with open(json_path, 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

# Save to JS
js_content = f"window.landscapeData = {json.dumps(data, ensure_ascii=False, indent=2)}"
with open(js_path, 'w', encoding='utf-8') as f:
    f.write(js_content)

print("Done!")
