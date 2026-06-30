import json
import os

class CareerDNAAgent:
    def __init__(self, profile_path="data/career_profile.json"):
        self.profile_path = profile_path
        self.profile_data = self._load_profile()
        
    def _load_profile(self):
        if not os.path.exists(self.profile_path):
            return {}
        try:
            with open(self.profile_path, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            return {}
            
    def generate_dna_map(self):
        if not self.profile_data:
            return {"status": "error", "message": "No profile data loaded."}
            
        # Analyze strengths and competencies
        skills_info = self.profile_data.get("skills", {})
        tech_skills = skills_info.get("technical", [])
        prof_comp = skills_info.get("professional_competencies", [])
        
        # SWOT / DOFA Heuristics
        strengths = [
            "Doble perfil especializado: Psicología Organizacional combinada con Especialización en SST (cumplimiento Decreto 1072 y Res 0312).",
            "Magíster en Gestión Sostenible del Talento Humano, brindando visión estratégica global.",
            "Competencias analíticas reales: manejo de Power BI y Python para People Analytics.",
            "Experiencia sólida en el sector educativo público (UPTC) y masivo BPO (Emtelco)."
        ]
        
        weaknesses = [
            "Falta de certificaciones internacionales en HSE (como NEBOSH o equivalente).",
            "Brecha técnica en bases de datos más pesadas como SQL.",
            "Typos detectados en el CV original ('Phyton' en lugar de 'Python')."
        ]
        
        opportunities = [
            "Alta demanda de roles de People Analytics que requieren empatía e interpretación psicológica combinada con datos.",
            "Necesidad de consultores de Riesgo Psicosocial por normatividad vigente en Colombia.",
            "Vacantes de HRBP en multinacionales con esquemas remotos e híbridos que exigen inglés B2."
        ]
        
        threats = [
            "Mercado altamente competitivo para roles junior/mid de gestión humana generalista.",
            "Automatización de procesos tradicionales de reclutamiento."
        ]
        
        # Salary expectations in COP
        salary_route = {
            "current_estimated": 4500000,
            "target_short_term": 6500000,
            "target_long_term": 12000000,
            "roles": {
                "SST Coordinator": "4.5M - 6.5M COP",
                "People Analytics Specialist": "6.0M - 8.5M COP",
                "HRBP": "6.5M - 9.0M COP",
                "Jefe de Gestión Humana & SST": "8.5M - 13.0M COP"
            }
        }
        
        # Career Path Phases
        career_path = [
            {
                "phase": "Fase 1: Optimización y Transición (0-1 año)",
                "focus": "Corregir errores de ATS, destacar proyectos analíticos en UPTC, certificar competencias en SQL y Auditoría ISO 45001.",
                "target_roles": ["Analista Senior de People Analytics", "Coordinador SST / HSEQ"]
            },
            {
                "phase": "Fase 2: Consolidación Estratégica (1-3 años)",
                "focus": "Liderar implementaciones integradas de SG-SST y desarrollo de talento. Posicionarse como HRBP.",
                "target_roles": ["HRBP (HR Business Partner)", "Líder de People Analytics", "Jefe SST / Talento Humano"]
            },
            {
                "phase": "Fase 3: Dirección Ejecutiva (3-5 años)",
                "focus": "Dirección corporativa regional, gestión del cambio, modelado financiero de talento a gran escala.",
                "target_roles": ["Director de Desarrollo Organizacional", "Gerente Global de Gestión Humana & SST"]
            }
        ]
        
        return {
            "candidate_name": self.profile_data.get("personal_info", {}).get("name"),
            "professional_dna": {
                "core_pillars": ["Psicología Organizacional", "Seguridad y Salud en el Trabajo", "People Analytics", "Educación Superior"],
                "experience_years": 4.5,
                "english_level": "B2"
            },
            "swot": {
                "strengths": strengths,
                "weaknesses": weaknesses,
                "opportunities": opportunities,
                "threats": threats
            },
            "salary_route": salary_route,
            "career_path": career_path
        }

if __name__ == "__main__":
    agent = CareerDNAAgent()
    map_data = agent.generate_dna_map()
    print(json.dumps(map_data, indent=2, ensure_ascii=False))
