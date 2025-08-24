#!/usr/bin/env python3
"""
Script to download Dragon Ball Chi Than Cap Nguoi Saiyan chapters 861-937
"""

import requests
from bs4 import BeautifulSoup
import time
import re
import os
from urllib.parse import urljoin

# List of chapter URLs to download
# Additional chapters 857-860
ADDITIONAL_URLS = [
    "https://truyenchuth.info/truyen-dragon-ball-chi-than-cap-nguoi-saiyan/chuong-857-than-kic.html",
    "https://truyenchuth.info/truyen-dragon-ball-chi-than-cap-nguoi-saiyan/chuong-858-bac-kaio-vui-den-phat-khoc.html",
    "https://truyenchuth.info/truyen-dragon-ball-chi-than-cap-nguoi-saiyan/chuong-859-lon-khong-duoc-chinh-minh-cung-nuoi-mot-cai.html",
    "https://truyenchuth.info/truyen-dragon-ball-chi-than-cap-nguoi-saiyan/chuong-860-son-goku-thinh-giao.html"
]

CHAPTER_URLS = ADDITIONAL_URLS
def clean_text(text):
    """Clean and normalize text content"""
    if not text:
        return ""
    
    # Remove extra whitespace and normalize line breaks
    text = re.sub(r'\s+', ' ', text.strip())
    text = re.sub(r'\n\s*\n', '\n\n', text)
    
    return text

def extract_chapter_content(url):
    """Extract chapter title and content from a chapter URL"""
    try:
        print(f"Downloading: {url}")
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
        
        response = requests.get(url, headers=headers, timeout=30)
        response.raise_for_status()
        response.encoding = 'utf-8'
        
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # Extract chapter title
        title_element = soup.find('h1') or soup.find('h2', class_='title') or soup.find('title')
        if title_element:
            title = clean_text(title_element.get_text())
        else:
            # Extract from URL as fallback
            title = url.split('/')[-1].replace('.html', '').replace('-', ' ').title()
        
        # Try different selectors for content
        content_selectors = [
            '.story-content',
            '.chapter-content', 
            '.content',
            '#story-content',
            '#chapter-content',
            '.post-content',
            '.entry-content',
            'div[class*="content"]',
            'div[id*="content"]'
        ]
        
        content = ""
        for selector in content_selectors:
            content_element = soup.select_one(selector)
            if content_element:
                # Remove script and style elements
                for script in content_element(["script", "style", "nav", "header", "footer"]):
                    script.decompose()
                
                content = clean_text(content_element.get_text())
                if len(content) > 100:  # Ensure we got substantial content
                    break
        
        if not content or len(content) < 50:
            # Fallback: try to get main content from body
            body = soup.find('body')
            if body:
                # Remove navigation, header, footer, sidebar elements
                for element in body.find_all(['nav', 'header', 'footer', 'aside', 'script', 'style']):
                    element.decompose()
                
                # Look for paragraphs that might contain story content
                paragraphs = body.find_all('p')
                content_parts = []
                for p in paragraphs:
                    text = clean_text(p.get_text())
                    if len(text) > 20:  # Only include substantial paragraphs
                        content_parts.append(text)
                
                content = '\n\n'.join(content_parts)
        
        if not content:
            content = "Không thể trích xuất nội dung chương này."
        
        return title, content
        
    except Exception as e:
        print(f"Error downloading {url}: {str(e)}")
        return f"Lỗi tải chương từ {url}", f"Không thể tải nội dung: {str(e)}"

def download_all_chapters():
    """Download all chapters and compile into a single markdown file"""
    all_chapters = []
    
    print(f"Starting download of {len(CHAPTER_URLS)} chapters...")
    
    for i, url in enumerate(CHAPTER_URLS, 1):
        print(f"Progress: {i}/{len(CHAPTER_URLS)}")
        
        title, content = extract_chapter_content(url)
        
        all_chapters.append({
            'title': title,
            'content': content,
            'url': url
        })
        
        # Be respectful to the server
        time.sleep(2)
    
    # Compile into markdown
    markdown_content = f"""# Dragon Ball Chi Than Cap Nguoi Saiyan - Chapters 857-860

**Tổng số chương:** {len(all_chapters)}
**Nguồn:** truyenchuth.info
**Thời gian tải:** {time.strftime('%Y-%m-%d %H:%M:%S')}

---

"""
    
    for i, chapter in enumerate(all_chapters, 1):
        markdown_content += f"""## Chương {856 + i}: {chapter['title']}

**URL:** {chapter['url']}

{chapter['content']}

---

"""
    
    return markdown_content

if __name__ == "__main__":
    # Create output directory if it doesn't exist
    os.makedirs("../input/dragonball-chi-than-cap-nguoi-saiyan", exist_ok=True)
    
    # Download additional chapters
    additional_content = download_all_chapters()
    
    # Save additional chapters to file
    additional_file = "../input/dragonball-chi-than-cap-nguoi-saiyan/chapters-857-860.md"
    with open(additional_file, 'w', encoding='utf-8') as f:
        f.write(additional_content)
    
    print(f"\nCompleted! Additional chapters saved to: {additional_file}")
    print(f"Additional content length: {len(additional_content)} characters")
    
    # Now merge with existing file if it exists
    existing_file = "../input/dragonball-chi-than-cap-nguoi-saiyan/chapters-861-937.md"
    if os.path.exists(existing_file):
        print("Merging with existing chapters 861-937...")
        
        # Read existing content
        with open(existing_file, 'r', encoding='utf-8') as f:
            existing_content = f.read()
        
        # Extract the content parts (skip headers)
        additional_chapters_content = additional_content.split('---\n', 2)[2] if '---\n' in additional_content else additional_content
        existing_chapters_content = existing_content.split('---\n', 2)[2] if '---\n' in existing_content else existing_content
        
        # Create combined file
        combined_content = f"""# Dragon Ball Chi Than Cap Nguoi Saiyan - Chapters 857-937

**Tổng số chương:** 97
**Nguồn:** truyenchuth.info
**Thời gian cập nhật:** {time.strftime('%Y-%m-%d %H:%M:%S')}

---

{additional_chapters_content}

{existing_chapters_content}"""
        
        # Save combined file
        combined_file = "../input/dragonball-chi-than-cap-nguoi-saiyan/chapters-857-937-combined.md"
        with open(combined_file, 'w', encoding='utf-8') as f:
            f.write(combined_content)
        
        print(f"Combined file saved to: {combined_file}")
        print(f"Total combined content length: {len(combined_content)} characters")
    else:
        print("Existing chapters 861-937 not found. Only additional chapters 857-860 downloaded.")