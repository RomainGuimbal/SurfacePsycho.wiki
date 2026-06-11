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
    """Get all .md files from gn-assets folder (excluding subdirectories for now)."""
    workspace_root = get_workspace_root()
    gn_assets_path = workspace_root / 'gn-assets'
    
    if not gn_assets_path.exists():
        print(f"Error: gn-assets folder not found at {gn_assets_path}")
        return []
    
    # Get all .md files in the root of gn-assets (not in subdirectories)
    files = []
    for file in sorted(gn_assets_path.glob('*.md')):
        if file.is_file():
            files.append(file.name)
    
    return files


def generate_modifier_links():
    """Generate markdown links for all modifiers."""
    files = get_all_modifier_files()
    
    if not files:
        print("No .md files found in gn-assets folder")
        return []
    
    links = []
    for filename in files:
        url_name = format_url_name(filename)
        # Remove .md to get display name
        display_name = filename.replace('.md', '')
        link = f"* [`{display_name}`](https://github.com/RomainGuimbal/SurfacePsycho/wiki/{url_name})"
        links.append(link)
    
    return links


def update_modifiers_tools_file():
    """Update the 3.-Modifers-and-Tools.md file with generated links."""
    workspace_root = get_workspace_root()
    md_file = workspace_root / '3.-Modifers-and-Tools.md'
    
    if not md_file.exists():
        print(f"Error: {md_file} not found")
        return False
    
    # Generate the links
    links = generate_modifier_links()
    if not links:
        print("No links generated")
        return False
    
    # Read the current file
    with open(md_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Create the new content for the Individual Modifiers section
    generated_content = "# Individual Modifiers, Node groups and Tools\n"
    generated_content += "\n".join(links) + "\n"
    
    # Find and replace the "Individual Modifiers" section
    # Pattern to match from "# Individual Modifiers..." to the next "# Meshing Modifiers"
    pattern = r'# Individual Modifiers, Node groups and Tools\n(.*?)(?=\n# Meshing Modifiers)'
    
    new_content = re.sub(
        pattern,
        generated_content.rstrip(),
        content,
        flags=re.DOTALL
    )
    
    # Write back to file
    with open(md_file, 'w', encoding='utf-8') as f:
        f.write(new_content)
    
    print(f"✓ Successfully updated {md_file}")
    print(f"✓ Generated {len(links)} modifier links")
    return True


def generate_links():
    print("Modifier Links Generator")
    print("-" * 50)
    
    # Show what will be generated
    links = generate_modifier_links()
    print(f"\nFound {len(links)} modifier files in gn-assets/\n")
    print("Sample links:")
    for link in links[:3]:
        print(link)
    if len(links) > 3:
        print(f"... and {len(links) - 3} more\n")
    
    # Update the file
    success = update_modifiers_tools_file()
    
    if success:
        print("\n✓ Generation complete!")
    else:
        print("\n✗ Generation failed!")

if __name__ == '__main__':
    generate_links()