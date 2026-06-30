import os
import json
from scripts.auto_apply import run_application
from agents.resume_customizer_agent import ResumeCustomizerAgent
from agents.cover_letter_agent import CoverLetterAgent

class ApplicationAgent:
    def __init__(self, applications_path="data/applications.json", jobs_path="data/jobs_found.json"):
        self.applications_path = applications_path
        self.jobs_path = jobs_path
        
    def apply_to_job(self, job_id, track_name, notes=""):
        # 1. Load job
        if not os.path.exists(self.jobs_path):
            return {"status": "error", "message": "Jobs database not found."}
            
        with open(self.jobs_path, "r", encoding="utf-8") as f:
            jobs = json.load(f)
            
        job = next((j for j in jobs if j["id"] == job_id), None)
        if not job:
            return {"status": "error", "message": f"Job {job_id} not found in database."}
            
        # 2. Customize CV
        customizer = ResumeCustomizerAgent()
        cv_res = customizer.customize_resume(job, track_name)
        
        # 3. Generate Cover Letter
        letter_agent = CoverLetterAgent()
        let_res = letter_agent.generate_cover_letter(job, track_name)
        
        # 4. Execute application runner
        res = run_application(
            job_id=job_id,
            custom_cv_path=cv_res["filepath"],
            cover_letter_path=let_res["filepath"],
            notes=notes or f"Aplicación realizada autónomamente en el track: {track_name.upper()}."
        )
        
        return res
        
    def update_status(self, application_id, new_status, status_notes=""):
        if not os.path.exists(self.applications_path):
            return {"status": "error", "message": "Applications database not found."}
            
        with open(self.applications_path, "r", encoding="utf-8") as f:
            apps = json.load(f)
            
        app = next((a for a in apps if a["application_id"] == application_id), None)
        if not app:
            return {"status": "error", "message": f"Application {application_id} not found."}
            
        app["status"] = new_status
        if status_notes:
            app["notes"] += f"\n[{new_status} Update]: {status_notes}"
            
        with open(self.applications_path, "w", encoding="utf-8") as f:
            json.dump(apps, f, indent=2, ensure_ascii=False)
            
        return {"status": "success", "application_id": application_id, "new_status": new_status}
        
    def get_applications(self):
        if not os.path.exists(self.applications_path):
            return []
        with open(self.applications_path, "r", encoding="utf-8") as f:
            return json.load(f)

if __name__ == "__main__":
    agent = ApplicationAgent()
    res = agent.apply_to_job("JOB_002", "analytics")
    print(res)
