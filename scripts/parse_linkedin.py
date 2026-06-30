import os
import json
import sys

def parse_linkedin(json_path):
    if not os.path.exists(json_path):
        print(f"Error: LinkedIn JSON file not found at {json_path}")
        return None
        
    try:
        with open(json_path, "r", encoding="utf-8") as f:
            data = json.load(f)
            
        print("--- LinkedIn Profile Summary ---")
        print(f"URL: {data.get('profile_url', 'N/A')}")
        print(f"Headline: {data.get('headline', 'N/A')}")
        print(f"About: {data.get('about', 'N/A')[:100]}...")
        print(f"Experience Count: {len(data.get('experience', []))}")
        print(f"Skills: {', '.join(data.get('skills', []))}")
        return data
    except Exception as e:
        print(f"Error parsing LinkedIn profile: {e}")
        return None

if __name__ == "__main__":
    path = "data/linkedin_profile.json"
    if len(sys.argv) > 1:
        path = sys.argv[1]
    parse_linkedin(path)
