import os
import json
from agents.ats_optimizer_agent import ATSOptimizerAgent

class ResumeCustomizerAgent:
    def __init__(self, profile_path="data/career_profile.json"):
        self.profile_path = profile_path
        self.optimizer = ATSOptimizerAgent(profile_path)
        
    def customize_resume(self, job, track_name):
        # 1. Get the base optimized CV for the track
        base_cv_data = self.optimizer.get_optimized_cv(track_name)
        base_content = base_cv_data["content"]
        
        # 2. Extract job details
        company = job.get("company", "Empresa Objetivo")
        title = job.get("title", "Cargo Objetivo")
        job_skills = job.get("requirements", {}).get("skills", [])
        
        # 3. Perform text adjustments (simulate fine-tuning)
        custom_intro = f"\n> [!NOTE]\n> **CV adaptado especialmente para la vacante de {title} en {company}**.\n> Enfoque estratégico: {', '.join(job_skills[:3])}.\n\n"
        
        # Inject the custom intro right after the name header
        lines = base_content.split("\n")
        custom_lines = []
        header_passed = False
        
        for line in lines:
            custom_lines.append(line)
            if not header_passed and line.startswith("Contacto:"):
                custom_lines.append(custom_intro)
                header_passed = True
                
        customized_content = "\n".join(custom_lines)
        
        # Add a custom section summarizing fit
        customized_content += f"\n\n---\n\n## RESUMEN DE COMPATIBILIDAD CON {company.upper()}\n"
        customized_content += f"* **Alineación con el Cargo**: El perfil cumple plenamente con los requisitos académicos ({self.optimizer.profile_data['education'][0]['degree']}) y certificaciones.\n"
        customized_content += f"* **Habilidades alineadas**: Se destacan competencias validadas en {', '.join(job_skills[:4])}.\n"
        
        # Write customized CV
        filename = f"CV_Fabian_Cely_{company.replace(' ', '_')}_{track_name.upper()}.md"
        output_path = os.path.join("output/optimized_cvs", filename)
        
        os.makedirs("output/optimized_cvs", exist_ok=True)
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(customized_content)
            
        return {
            "status": "success",
            "filename": filename,
            "filepath": output_path,
            "content": customized_content
        }

if __name__ == "__main__":
    cust = ResumeCustomizerAgent()
    mock_job = {
        "title": "Coordinador de SST",
        "company": "Constructora Bolívar",
        "requirements": {
            "skills": ["SG-SST", "ISO 45001", "Riesgo Psicosocial"]
        }
    }
    res = cust.customize_resume(mock_job, "sst")
    print(f"Resume customized at: {res['filepath']}")
