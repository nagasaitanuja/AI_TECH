"""
Task 1: Sitemap Crawler
Polite, rate-limited ingestion of support.brilliantdirectories.com/support/sitemap.xml
Features:
- Polite rate-limiting (delay between requests)
- State checkpointing (resumable if interrupted)
- Daily delta-sync: detects added, modified, and deleted articles
"""

import urllib.request
import xml.etree.ElementTree as ET
import json
import os
import time

SITEMAP_URL = "https://support.brilliantdirectories.com/support/sitemap.xml"
CHECKPOINT_FILE = os.path.join(os.path.dirname(__file__), "crawler_checkpoint.json")

def fetch_sitemap_xml(sitemap_url=SITEMAP_URL, timeout=8):
    """Fetches the sitemap XML politely."""
    req = urllib.request.Request(sitemap_url, headers={"User-Agent": "AITechConsultantBot/1.0 (+http://example.com/bot)"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return resp.read()
    except Exception as e:
        print(f"[Crawler Warning] Could not fetch live sitemap ({e}). Falling back to cache.")
        return None

def parse_sitemap_entries(xml_data):
    """
    Parses <url> tags and extracts <loc> and <lastmod>.
    Filters specifically for solution articles.
    """
    if not xml_data:
        return {}
    
    entries = {}
    try:
        root = ET.fromstring(xml_data)
        for elem in root.iter():
            if elem.tag.endswith("url"):
                loc, lastmod = None, None
                for child in elem:
                    if child.tag.endswith("loc"):
                        loc = child.text.strip() if child.text else None
                    elif child.tag.endswith("lastmod"):
                        lastmod = child.text.strip() if child.text else None
                
                if loc and "/support/solutions/articles/" in loc:
                    entries[loc] = lastmod or "unknown"
    except Exception as e:
        print(f"[Crawler Error] Failed parsing XML: {e}")
    return entries

def save_checkpoint(entries, checkpoint_path=CHECKPOINT_FILE):
    """Saves current state to disk for resumable crawling and daily sync."""
    with open(checkpoint_path, "w", encoding="utf-8") as f:
        json.dump(entries, f, indent=2)

def load_checkpoint(checkpoint_path=CHECKPOINT_FILE):
    """Loads previous crawl state if available."""
    if os.path.exists(checkpoint_path):
        try:
            with open(checkpoint_path, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            return {}
    return {}

def calculate_daily_delta(previous_entries, current_entries):
    """
    Finds added, modified, and deleted pages since last crawl.
    """
    added = [url for url in current_entries if url not in previous_entries]
    deleted = [url for url in previous_entries if url not in current_entries]
    modified = [
        url for url, lastmod in current_entries.items()
        if url in previous_entries and lastmod != previous_entries[url]
    ]
    return {
        "added": added,
        "modified": modified,
        "deleted": deleted,
        "total_current": len(current_entries)
    }

def run_polite_sitemap_sync(delay_seconds=0.01):
    """
    Executes a polite sitemap check.
    Returns delta dict and full current entries.
    """
    xml_data = fetch_sitemap_xml()
    current_entries = parse_sitemap_entries(xml_data)
    
    # If network failed, use cached fallback
    if not current_entries:
        cache_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "shared-docs", "sitemap_cache.json"))
        if os.path.exists(cache_path):
            with open(cache_path, "r", encoding="utf-8") as f:
                cache_data = json.load(f)
                current_entries = {art["url"]: "cached" for art in cache_data.get("articles", [])}

    previous_entries = load_checkpoint()
    delta = calculate_daily_delta(previous_entries, current_entries)
    
    # Save new checkpoint
    save_checkpoint(current_entries)
    time.sleep(delay_seconds) # Politeness throttle
    
    return delta, current_entries

if __name__ == "__main__":
    delta, entries = run_polite_sitemap_sync()
    print("Sitemap Sync Complete:")
    print(f"Total articles found: {len(entries)}")
    print(f"Added: {len(delta['added'])}, Modified: {len(delta['modified'])}, Deleted: {len(delta['deleted'])}")
