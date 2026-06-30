import os
import json
import yaml

class JobMatchingAgent:
    def __init__(self, profile_path="data/career_profile.json", weights_path="config/weights.yaml"):
        self.profile_path = profile_path
        self.weights_path = weights_path
        self.profile = self._load_json(profile_path)
        self.weights_data = self._load_yaml(weights_path)
        
    def _load_json(self, path):
        if not os.path.exists(path):
            return {}
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
            
    def _load_yaml(self, path):
        if not os.path.exists(path):
            # Fallback hardcoded weights
            return {
                "matching_weights": {
                    "skills": 0.30,
                    "experience": 0.25,
                    "education": 0.15,
                    "salary": 0.10,
                    "modality": 0.10,
                    "language": 0.10
                }
            }
        with open(path, "r", encoding="utf-8") as f:
            return yaml.safe_load(f)
            
    def calculate_match(self, job):
        weights = self.weights_data.get("matching_weights", {})
        
        # 1. Skills Compatibility (30%)
        job_skills = [s.lower() for s in job.get("requirements", {}).get("skills", [])]
        user_skills = [s.lower() for s in self.profile.get("skills", {}).get("technical", [])] + \
                      [s.lower() for s in self.profile.get("skills", {}).get("professional_competencies", [])]
        
        # Include certifications as skills to make it robust
        for cert in self.profile.get("complementary_education", []):
            user_skills.append(cert.get("title", "").lower())
            
        matched_skills = [s for s in job_skills if any(s in us or us in s for us in user_skills)]
        skills_score = (len(matched_skills) / len(job_skills) * 100) if job_skills else 100
        
        # 2. Experience Compatibility (25%)
        # Fabián has ~4.5 years total experience (2020 to 2022 = 2.5y, 2023 to present = 3.0y roughly)
        user_exp_years = 4.5
        required_exp = job.get("requirements", {}).get("experience_years", 0)
        if required_exp <= user_exp_years:
            exp_score = 100
        else:
            exp_score = max(0, 100 - (required_exp - user_exp_years) * 20)
            
        # 3. Education Compatibility (15%)
        # User has Maestría and Especialización.
        required_edu = job.get("requirements", {}).get("education", "").lower()
        user_degrees = [d.get("degree", "").lower() for d in self.profile.get("education", [])]
        
        edu_score = 70 # baseline
        if not required_edu:
            edu_score = 100
        elif any(req in deg for req in ["maestría", "master", "magister"] for deg in user_degrees):
            edu_score = 100
        elif any(req in deg for req in ["especialización", "posgrado", "especialista"] for deg in user_degrees):
            edu_score = 100
        elif any(req in deg for req in ["psicólogo", "psicología", "profesional", "pregrado"] for deg in user_degrees):
            edu_score = 100
            
        # 4. Salary Compatibility (10%)
        # Expectation: 4.5M to 8M COP.
        job_salary = job.get("salary", 0)
        salary_score = 100
        if job_salary > 0:
            if 4000000 <= job_salary <= 9500000:
                salary_score = 100
            elif job_salary < 4000000:
                # Deduct points if too low
                salary_score = max(0, 100 - ((4000000 - job_salary) / 100000))
            else:
                # Higher salary is great!
                salary_score = 100
                
        # 5. Modality Compatibility (10%)
        # User is fine with Remote, Hybrid, but prefers them over full On-site.
        job_modal = job.get("modality", "").lower()
        if "remoto" in job_modal or "remote" in job_modal:
            modal_score = 100
        elif "híbrido" in job_modal or "hybrid" in job_modal:
            modal_score = 90
        else: # Presencial / On-site
            modal_score = 70
            
        # 6. Language Compatibility (10%)
        # User has English B2, Spanish Native
        job_lang = [l.lower() for l in job.get("requirements", {}).get("languages", ["español"])]
        lang_score = 100
        if "inglés" in job_lang or "english" in job_lang:
            # B2 fits most roles, but if it is full native required it could be lower
            lang_score = 95
            
        # Calculate Weighted Average
        total_score = (
            (skills_score * weights.get("skills", 0.30)) +
            (exp_score * weights.get("experience", 0.25)) +
            (edu_score * weights.get("education", 0.15)) +
            (salary_score * weights.get("salary", 0.10)) +
            (modal_score * weights.get("modality", 0.10)) +
            (lang_score * weights.get("language", 0.10))
        )
        
        final_score = int(total_score)
        
        # Classification Tier
        tier = "No aplicar"
        if final_score >= 95:
            tier = "Prioridad Máxima"
        elif final_score >= 90:
            tier = "Aplicación Inmediata"
        elif final_score >= 80:
            tier = "Muy Recomendada"
        elif final_score >= 70:
            tier = "Recomendada"
        elif final_score >= 60:
            tier = "Opcional"
            
        return {
            "score": final_score,
            "tier": tier,
            "breakdown": {
                "skills_score": int(skills_score),
                "experience_score": int(exp_score),
                "education_score": int(edu_score),
                "salary_score": int(salary_score),
                "modality_score": int(modal_score),
                "language_score": int(lang_score)
            },
            "matched_skills": matched_skills,
            "missing_skills": [s for s in job_skills if s not in matched_skills]
        }

if __name__ == "__main__":
    matcher = JobMatchingAgent()
    mock_job = {
        "title": "Coordinador SST",
        "salary": 5000000,
        "modality": "Híbrido",
        "requirements": {
            "skills": ["SG-SST", "ISO 45001", "Riesgo Psicosocial", "COPASST", "Auditoría"],
            "experience_years": 3,
            "education": "Especialización en SST",
            "languages": ["Español"]
        }
    }
    print(json.dumps(matcher.calculate_match(mock_job), indent=2, ensure_ascii=False))
