import json
import os

def classify_job(job):
    title = job.get("title", "").lower()
    description = job.get("description", "").lower()
    skills = [s.lower() for s in job.get("requirements", {}).get("skills", [])]
    
    # Executive check
    executive_keywords = ["jefe", "gerente", "director", "coordinador nacional", "lead", "head"]
    is_executive = any(ek in title for ek in executive_keywords)
    
    # SST check
    sst_keywords = ["sst", "seguridad y salud", "prevencion de riesgos", "hse", "hseq", "copasst", "iso 45001"]
    is_sst = any(sk in title or sk in description or sk in skills for sk in sst_keywords)
    
    # Analytics check
    analytics_keywords = ["analytics", "analyst", "bi", "power bi", "python", "sql", "data", "reporting", "tableros", "planeacion"]
    is_analytics = any(ak in title or ak in description or ak in skills for ak in analytics_keywords)
    
    # Determine primary track
    tracks = []
    if is_executive:
        tracks.append("executive")
    if is_sst:
        tracks.append("sst")
    if is_analytics:
        tracks.append("analytics")
        
    # Default is hr if it relates to talent, or if no other track matched
    hr_keywords = ["recursos humanos", "talent", "hr", "organizational", "desarrollo humano", "seleccion", "clima", "capacitacion", "bienestar"]
    is_hr = any(hk in title or hk in description or hk in skills for hk in hr_keywords)
    
    if is_hr or not tracks:
        tracks.append("hr")
        
    return tracks

def classify_all_jobs(jobs_path):
    if not os.path.exists(jobs_path):
        return {}
        
    with open(jobs_path, "r", encoding="utf-8") as f:
        jobs = json.load(f)
        
    classified = {
        "sst": [],
        "hr": [],
        "analytics": [],
        "executive": []
    }
    
    for job in jobs:
        tracks = classify_job(job)
        for t in tracks:
            classified[t].append(job)
            
    return classified

if __name__ == "__main__":
    db = "data/jobs_found.json"
    res = classify_all_jobs(db)
    for track, jobs in res.items():
        print(f"Track: {track.upper()} - {len(jobs)} jobs classified.")
        for j in jobs[:2]:
            print(f"  * {j['title']} ({j['company']})")
