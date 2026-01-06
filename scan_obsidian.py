import os
import frontmatter
import json
import urllib.parse

def scan_vault(vault_path, vault_name="AIC-000", link_prefix=""):
    technologies = []
    
    # 遍历所有 markdown 文件
    for root, dirs, files in os.walk(vault_path):
        for file in files:
            if file.endswith(".md"):
                file_path = os.path.join(root, file)
                
                try:
                    # 读取文件内容
                    with open(file_path, 'r', encoding='utf-8') as f:
                        content = f.read()

                    # 尝试解析 Frontmatter
                    try:
                        post = frontmatter.loads(content)
                    except Exception as fm_error:
                        # 如果 Frontmatter 解析失败（比如格式不对），我们不应该崩溃，而是尝试把这篇笔记作为“未分类”处理
                        # 或者跳过。这里我们选择创建一个只有基本信息的对象。
                        print(f"Warning: Could not parse frontmatter for {file}: {fm_error}")
                        # 手动构造一个空的 post 对象，内容为原文
                        post = frontmatter.Post(content)
                        post.metadata = {} # 空元数据

                    # 即使没有 frontmatter，只要在特定文件夹下，或者符合某些规则，我们也可以收录
                    # 这里为了演示，我们放宽条件：如果 metadata 里没有 type，但它在某些目录下，也算 technology
                    
                    # 自动推断类别（基于文件夹结构）
                    # 获取相对于 vault_path 的相对路径，以保留多级目录结构
                    rel_path = os.path.relpath(file_path, vault_path)
                    # 获取文件所在的目录名作为 category
                    folder_name = os.path.dirname(rel_path)
                    
                    # 如果文件在根目录下，folder_name 会是空字符串，标记为 'Uncategorized'
                    category = folder_name if folder_name else 'Uncategorized'
                    # 处理 Windows 路径分隔符
                    category = category.replace('\\', '/')
                    
                    # 构建 Obsidian 完整路径 (用于 Link)
                    # rel_path 是例如 "ERP系统\CargoWare.md"
                    # link_prefix 是例如 "🔧物流行业技术方案"
                    # 组合后: "🔧物流行业技术方案/ERP系统/CargoWare" (去掉 .md)
                    
                    clean_rel_path = rel_path.replace('\\', '/')
                    if clean_rel_path.endswith('.md'):
                        clean_rel_path = clean_rel_path[:-3]
                        
                    full_obsidian_path = clean_rel_path
                    if link_prefix:
                        full_obsidian_path = f"{link_prefix}/{clean_rel_path}"
                        
                    # 编码路径
                    encoded_path = urllib.parse.quote(full_obsidian_path)
                    encoded_vault = urllib.parse.quote(vault_name)

                    # 决定是否收录：
                    # 只要是 markdown 文件，且不在排除列表中，都收录
                    # 这样能最大程度还原文件夹结构
                    should_include = True 
                    
                    # 排除一些非技术类的文件夹（可选）
                    exclude_folders = ['.obsidian', '.git', '.trash', '模板']
                    if any(ex in category for ex in exclude_folders):
                        should_include = False

                    if should_include:
                        tech_item = {
                            "id": file.replace(".md", ""), 
                            "name": post.get('name', file.replace(".md", "")),
                            # 强制使用文件夹作为 Category，忽略 Frontmatter 中的定义（除非用户明确想覆盖）
                            "category": category,
                            "status": post.get('status', 'inbox'),
                            "tags": post.get('tags', []),
                            "providers": post.get('providers', []),
                            "link": f"obsidian://open?vault={encoded_vault}&file={encoded_path}" 
                        }
                        technologies.append(tech_item)
                        # print(f"Found: {tech_item['name']}") # 减少日志输出
                except Exception as e:
                    print(f"Error reading {file}: {e}")

    return technologies

if __name__ == "__main__":
    # 使用用户提供的真实 Vault 路径
    # 注意：这里是 Vault 中的一个子文件夹，但我们只扫描这个子文件夹
    vault_path = r"C:\Users\ryshi\Documents\AIC-000\🔧物流行业技术方案"
    
    # Obsidian Vault 名称 (用户指定的)
    VAULT_NAME = "AIC-000"
    # 链接前缀 (因为我们扫描的是 Vault 下的一个子目录，所以链接路径需要补全)
    LINK_PREFIX = "🔧物流行业技术方案"

    # 检查路径是否存在
    if not os.path.exists(vault_path):
        print(f"Warning: Path not found: {vault_path}")
        print("Falling back to mock path for demonstration...")
        vault_path = "./mock_obsidian_vault"
        VAULT_NAME = "MyVault" # Mock vault name
        LINK_PREFIX = ""
    else:
        print(f"Scanning Vault Sub-folder at: {vault_path}")
    
    data = scan_vault(vault_path, VAULT_NAME, LINK_PREFIX)
    
    # 修正所有数据的链接
    # (已在 scan_vault 内部处理)
    pass

    # 输出到 JSON 文件 (Backup)
    output_path_json = "./logistics-tech-landscape-v2/data/landscape.json"
    os.makedirs(os.path.dirname(output_path_json), exist_ok=True)
    with open(output_path_json, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    # 输出到 data.js (Web直接使用)
    output_path_js = "./logistics-tech-landscape-v2/data/data.js"
    with open(output_path_js, 'w', encoding='utf-8') as f:
        json_str = json.dumps(data, ensure_ascii=False, indent=2)
        f.write(f"window.landscapeData = {json_str};")
        
    print(f"\nSuccessfully generated {output_path_js} with {len(data)} items.")
