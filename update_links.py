#!/usr/bin/env python3
"""
Script to update links in index.html using filename_mapping.json
"""

import json
import re
from pathlib import Path

def update_links(html_content, mapping):
    """
    Update all href links in HTML content based on the mapping
    """
    # Pattern to match href attributes
    href_pattern = r'href="([^"]+\.html)"'
    
    def replace_link(match):
        old_link = match.group(1)
        # Check if this link needs to be replaced
        if old_link in mapping:
            new_link = mapping[old_link]
            return f'href="{new_link}"'
        return match.group(0)
    
    # Replace all matching links
    updated_content = re.sub(href_pattern, replace_link, html_content)
    return updated_content

def main():
    # Load the filename mapping
    mapping_file = Path('filename_mapping.json')
    if not mapping_file.exists():
        print(f"Error: {mapping_file} not found!")
        return
    
    with open(mapping_file, 'r', encoding='utf-8') as f:
        mapping = json.load(f)
    
    # Read index.html
    index_file = Path('index.html')
    if not index_file.exists():
        print(f"Error: {index_file} not found!")
        return
    
    with open(index_file, 'r', encoding='utf-8') as f:
        html_content = f.read()
    
    # Update the links
    updated_content = update_links(html_content, mapping)
    
    # Check if any changes were made
    if updated_content == html_content:
        print("No links were updated (they may already be correct)")
    else:
        # Count how many links were updated
        old_links = re.findall(r'href="([^"]+\.html)"', html_content)
        new_links = re.findall(r'href="([^"]+\.html)"', updated_content)
        
        changed_count = 0
        for old, new in zip(old_links, new_links):
            if old != new:
                changed_count += 1
                print(f"Updated: {old} -> {new}")
        
        # Write the updated content back
        with open(index_file, 'w', encoding='utf-8') as f:
            f.write(updated_content)
        
        print(f"\nTotal links updated: {changed_count}")
        print(f"index.html has been successfully updated!")

if __name__ == "__main__":
    main()