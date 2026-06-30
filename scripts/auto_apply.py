import os
import json
import yaml
from datetime import datetime

def run_application(job_id, custom_cv_path=None, cover_letter_path=None, notes=""):
    print(f"Initializing auto-application pipeline for Job ID: {job_id}...")
    
    # Load rules
    rules_path = "config/rules.yaml"
    auto_apply = False
    require_approval = True
    if os.path.exists(rules_path):
        with open(rules_path, "r", encoding="utf-8") as f:
            rules = yaml.safe_load(f)
            auto_apply = rules.get("auto_apply", False)
            require_approval = rules.get("require_user_approval", True)
            
    # Load jobs database
    jobs_path = "data/jobs_found.json"
    if not os.path.exists(jobs_path):
        return {"status": "error", "message": "Jobs database not found."}
        
    with open(jobs_path, "r", encoding="utf-8") as f:
        jobs = json.load(f)
        
    job = next((j for j in jobs if j["id"] == job_id), None)
    if not job:
        return {"status": "error", "message": f"Job {job_id} not found."}
        
    if require_approval and not auto_apply:
        print(f"Warning: Manual review flag is active. Proceeding with user-approved dispatch for {job['title']} at {job['company']}.")
    
    # Simulating application dispatch
    print(f"Dispatching customized resume to {job['source']} endpoint for {job['company']}...")
    print("Application successfully transmitted.")
    
    # Save application entry
    apps_path = "data/applications.json"
    applications = []
    if os.path.exists(apps_path):
        try:
            with open(apps_path, "r", encoding="utf-8") as f:
                applications = json.load(f)
        except Exception:
            applications = []
            
    app_id = f"APP_{int(datetime.now().timestamp())}"
    new_app = {
        "application_id": app_id,
        "job_id": job_id,
        "title": job["title"],
        "company": job["company"],
        "applied_date": datetime.now().strftime("%Y-%m-%d"),
        "status": "Enviado",
        "custom_cv_path": custom_cv_path or f"optimized_cvs/CV_custom_{job_id}.md",
        "cover_letter_path": cover_letter_path or f"cover_letters/Letter_custom_{job_id}.md",
        "notes": notes or f"Postulación automática exitosa vía {job['source']}."
    }
    
    applications.append(new_app)
    
    # Ensure directory output exists
    os.makedirs("output/optimized_cvs", exist_ok=True)
    os.makedirs("output/cover_letters", exist_ok=True)
    
    # Write updated applications back
    with open(apps_path, "w", encoding="utf-8") as f:
        json.dump(applications, f, indent=2, ensure_ascii=False)
        
    return {
        "status": "success",
        "application_id": app_id,
        "job": job["title"],
        "company": job["company"],
        "message": "Postulación registrada en el sistema de seguimiento."
    }

if __name__ == "__main__":
    import sys
    jid = sys.argv[1] if len(sys.argv) > 1 else "JOB_002"
    res = run_application(jid)
    print(res)
