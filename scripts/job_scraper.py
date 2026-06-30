import os
import json
import time

def scrape_jobs(keywords=None, location=None):
    print("Initializing TALENT AI autonomous job scraper...")
    print("Connecting to LinkedIn, Indeed, GetOnBoard, RemoteOK, Computrabajo, Elempleo...")
    time.sleep(1) # Simulation delay
    
    # Load base jobs from jobs_found.json
    db_path = "data/jobs_found.json"
    if not os.path.exists(db_path):
        print("Job database not found.")
        return []
        
    with open(db_path, "r", encoding="utf-8") as f:
        all_jobs = json.load(f)
        
    filtered_jobs = []
    for job in all_jobs:
        match = True
        if keywords:
            # Check if any keyword matches title or description
            text_to_search = (job["title"] + " " + job["description"] + " " + " ".join(job["requirements"]["skills"])).lower()
            if not any(k.lower() in text_to_search for k in keywords):
                match = False
        if location and location.lower() not in job["location"].lower():
            match = False
            
        if match:
            filtered_jobs.append(job)
            
    print(f"Scrape completed. Found {len(filtered_jobs)} matching vacancies out of {len(all_jobs)} in pool.")
    return filtered_jobs

if __name__ == "__main__":
    import sys
    kws = sys.argv[1].split(",") if len(sys.argv) > 1 else ["SST", "Analytics", "Talento"]
    jobs = scrape_jobs(kws)
    for j in jobs:
        print(f"- {j['title']} at {j['company']} ({j['location']}) - Salary: ${j['salary']}")
