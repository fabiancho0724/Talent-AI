import os
import json
from scripts.job_scraper import scrape_jobs

class JobScraperAgent:
    def __init__(self, profile_path="data/career_profile.json"):
        self.profile_path = profile_path
        
    def run_scraper(self, target_keywords=None):
        if not target_keywords:
            # Default keywords based on user profile
            target_keywords = ["SST", "Seguridad y Salud", "Talento Humano", "People Analytics", "HRBP", "Desarrollo Organizacional"]
            
        print(f"JobScraperAgent: Triggering scraper with keywords: {target_keywords}")
        scraped_jobs = scrape_jobs(target_keywords)
        
        # Save to jobs_found.json if it is a new run
        jobs_path = "data/jobs_found.json"
        
        # Merge or update
        existing_jobs = []
        if os.path.exists(jobs_path):
            with open(jobs_path, "r", encoding="utf-8") as f:
                try:
                    existing_jobs = json.load(f)
                except Exception:
                    existing_jobs = []
                    
        # Match by ID or Title to prevent duplicates
        existing_ids = {j.get("id") for j in existing_jobs if j.get("id")}
        
        added_count = 0
        for job in scraped_jobs:
            if job.get("id") not in existing_ids:
                existing_jobs.append(job)
                added_count += 1
                
        if added_count > 0:
            with open(jobs_path, "w", encoding="utf-8") as f:
                json.dump(existing_jobs, f, indent=2, ensure_ascii=False)
                
        return {
            "status": "success",
            "found_count": len(scraped_jobs),
            "added_to_db": added_count,
            "jobs": scraped_jobs
        }

if __name__ == "__main__":
    agent = JobScraperAgent()
    res = agent.run_scraper()
    print(f"Scraper agent completed. Found: {res['found_count']} jobs, Added: {res['added_to_db']} new jobs.")
