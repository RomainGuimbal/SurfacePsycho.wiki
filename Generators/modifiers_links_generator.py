#!/usr/bin/env python3
"""
Generator for creating modifier links in 3.-Modifers-and-Tools.md
Scans the gn-assets folder and generates markdown links for all files.
"""

import os
import re
from pathlib import Path


def get_workspace_root():
    """Get the root directory of the SP-Wiki workspace."""
    return Path(__file__).parent.parent


def format_url_name(filename):
    """Convert filename to URL format by replacing spaces with dashes and removing .md extension."""
    # Remove .md extension
    name = filename.replace('.md', '')
    # Replace spaces with dashes
    url_name = name.replace(' ', '-')
    return url_name


def get_all_modifier_files():
    """Get all .md files from gn-assets folder, including subfolders."""
    workspace_root = get_workspace_root()
    gn_assets_path = workspace_root / 'gn-assets'
    
    if not gn_assets_path.exists():
        print(f"Error: gn-assets folder not found at {gn_assets_path}")
        return []
    
    files = []
    for file in sorted(gn_assets_path.rglob('*.md')):
        if file.is_file():
            files.append(file)
    
    return files


def get_category_name(file_path, gn_assets_path):
    """Return the top-level category name for a file path."""
    try:
        relative_parent = file_path.parent.relative_to(gn_assets_path)
    except ValueError:
        return 'Uncategorized'
    if relative_parent.parts:
        return relative_parent.parts[0]
    return 'Uncategorized'


def generate_modifier_links():
    """Generate markdown links for all modifiers grouped by category."""
    workspace_root = get_workspace_root()
    gn_assets_path = workspace_root / 'gn-assets'
    files = get_all_modifier_files()
    
    if not files:
        print("No .md files found in gn-assets folder")
        return {}
    
    grouped_links = {}
    for file_path in files:
        category = get_category_name(file_path, gn_assets_path)
        display_name = file_path.stem
        url_name = format_url_name(display_name)
        link = f"* [`{display_name}`](https://github.com/RomainGuimbal/SurfacePsycho/wiki/{url_name})"
        grouped_links.setdefault(category, []).append((display_name, link))
    
    for category, links in grouped_links.items():
        grouped_links[category] = sorted(links, key=lambda item: item[0].lower())
    grouped_links = dict(sorted(grouped_links.items(), key=lambda pair: pair[0].lower()))
    
    return grouped_links


def update_modifiers_tools_file():
    """Update the 3.-Modifers-and-Tools.md file with generated links."""
    workspace_root = get_workspace_root()
    md_file = workspace_root / '3.-Modifers-and-Tools.md'
    
    if not md_file.exists():
        print(f"Error: {md_file} not found")
        return False
    
    grouped_links = generate_modifier_links()
    if not grouped_links:
        print("No links generated")
        return False
    
    with open(md_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    generated_content = "# Individual Modifiers, Node groups and Tools\n\n"
    for category, links in grouped_links.items():
        if category != 'Uncategorized':
            generated_content += f'## {category}\n'
        for _, link in links:
            generated_content += f'{link}\n'
        generated_content += '\n'
    
    pattern = r'# Individual Modifiers, Node groups and Tools\n(.*?)(?=\n# Meshing Modifiers)'
    new_content = re.sub(
        pattern,
        generated_content.rstrip(),
        content,
        flags=re.DOTALL
    )
    
    with open(md_file, 'w', encoding='utf-8') as f:
        f.write(new_content)
    
    total_links = sum(len(links) for links in grouped_links.values())
    print(f"✓ Successfully updated {md_file}")
    print(f"✓ Generated {total_links} modifier links")
    return True


def generate_links():
    print("Modifier Links Generator")
    print("-" * 50)
    
    grouped_links = generate_modifier_links()
    total = sum(len(links) for links in grouped_links.values())
    print(f"\nFound {total} modifier files in gn-assets/\n")
    print("Sample links:")
    sample_count = 0
    for category, links in grouped_links.items():
        for _, link in links:
            if sample_count >= 3:
                break
            print(link)
            sample_count += 1
        if sample_count >= 3:
            break
    if total > 3:
        print(f"... and {total - 3} more\n")
    
    # Update the file
    success = update_modifiers_tools_file()
    
    if success:
        print("\n✓ Generation complete!")
    else:
        print("\n✗ Generation failed!")

if __name__ == '__main__':
    generate_links()