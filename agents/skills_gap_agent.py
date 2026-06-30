import os
import json

class SkillsGapAgent:
    def __init__(self, profile_path="data/career_profile.json"):
        self.profile_path = profile_path
        self.profile = self._load_profile()
        
    def _load_profile(self):
        if not os.path.exists(self.profile_path):
            return {}
        with open(self.profile_path, "r", encoding="utf-8") as f:
            return json.load(f)
            
    def analyze_gaps(self):
        skills_data = self.profile.get("skills", {})
        tech_skills = [s.lower() for s in skills_data.get("technical", [])]
        prof_comp = [s.lower() for s in skills_data.get("professional_competencies", [])]
        all_user_skills = tech_skills + prof_comp
        
        # Add complementary education titles
        for cert in self.profile.get("complementary_education", []):
            all_user_skills.append(cert.get("title", "").lower())
            
        gaps = {}
        
        # 1. SST Track requirements
        sst_reqs = ["decreto 1072", "resolución 0312", "iso 45001", "hseq", "riesgo psicosocial", "licencia sst"]
        sst_missing = [r for r in sst_reqs if not any(r in us for us in all_user_skills)]
        
        # Advanced SST gaps (career growth)
        sst_advanced_gaps = []
        if "hseq" in sst_missing or "hseq" not in all_user_skills:
            sst_advanced_gaps.append("Conocimiento integrado en Medio Ambiente (ISO 14001) y Calidad (ISO 9001).")
        sst_advanced_gaps.append("Certificación internacional de Seguridad Industrial (como NEBOSH IGC o OSHA 30h).")
        
        gaps["sst"] = {
            "track_label": "Coordinador / Especialista SST",
            "missing_foundational": sst_missing,
            "missing_advanced": sst_advanced_gaps,
            "overall_gap_status": "Bajo (Perfil muy alineado, licencia y auditoría ISO 45001 completadas)"
        }
        
        # 2. People Analytics Track requirements
        pa_reqs = ["power bi", "excel", "python", "sql", "people analytics", "modelado de datos", "etl"]
        pa_missing = []
        for r in pa_reqs:
            if r == "python":
                # Check for typo as missing python
                if "python" not in all_user_skills and "phyton" in all_user_skills:
                    pa_missing.append("python (typo detected in CV: 'phyton')")
                elif "python" not in all_user_skills:
                    pa_missing.append("python")
            elif not any(r in us for us in all_user_skills):
                pa_missing.append(r)
                
        gaps["people_analytics"] = {
            "track_label": "Analista / Especialista en People Analytics",
            "missing_foundational": pa_missing,
            "missing_advanced": ["Integración con bases de datos en la nube (AWS/Azure/GCP)", "Modelado predictivo de rotación con Machine Learning"],
            "overall_gap_status": "Medio (Requiere corregir typo de Python y capacitarse formalmente en SQL)"
        }
        
        # 3. HRBP / HR Manager Track requirements
        hr_reqs = ["clima laboral", "desarrollo organizacional", "escuela de líderes", "gestión del cambio", "agile hr", "ingles b2"]
        hr_missing = [r for r in hr_reqs if not any(r in us for us in all_user_skills)]
        
        gaps["hr_leader"] = {
            "track_label": "HR Business Partner / Jefe de Talento Humano",
            "missing_foundational": hr_missing,
            "missing_advanced": ["Metodologías ágiles aplicadas a Recursos Humanos (Agile HR / Scrum)", "Certificación en Gestión del Cambio (Prosci o similar)"],
            "overall_gap_status": "Bajo-Medio (Excelente base en desarrollo y Escuela de Líderes; requiere incorporar Agile y Cambio)"
        }
        
        return gaps

if __name__ == "__main__":
    agent = SkillsGapAgent()
    gaps = agent.analyze_gaps()
    print("Gap analysis for People Analytics:")
    print(gaps["people_analytics"])
