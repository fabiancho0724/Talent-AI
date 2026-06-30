import os
import json

class LinkedInMonitorAgent:
    def __init__(self, profile_path="data/linkedin_profile.json"):
        self.profile_path = profile_path
        self.profile_url = "www.linkedin.com/in/fabianleonardocely0724"
        self.profile_data = self._load_profile()
        
    def _load_profile(self):
        if not os.path.exists(self.profile_path):
            return {}
        try:
            with open(self.profile_path, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            return {}
            
    def audit_profile(self):
        if not self.profile_data:
            return {"status": "error", "message": "No hay datos de perfil cargados."}
            
        headline = self.profile_data.get("headline", "").lower()
        about = self.profile_data.get("about", "").lower()
        skills = [s.lower() for s in self.profile_data.get("skills", [])]
        
        # Checking for SST alignment
        has_sst = "sst" in headline or "seguridad" in headline or "salud" in headline
        has_licencia = "licencia" in headline or "licencia" in about
        
        # Checking for AI alignment
        has_ai = any(kw in headline or kw in about or kw in skills for kw in ["ia", "inteligencia artificial", "artificial intelligence", "prompt engineering", "chatgpt"])
        
        # Checking for Analytics alignment
        has_analytics = "analytics" in headline or "bi" in headline or "power bi" in headline or "datos" in headline
        
        issues = []
        recommendations = []
        
        # Audit checks
        if not has_ai:
            issues.append("El perfil digital de LinkedIn no menciona competencias en Inteligencia Artificial Generativa o Prompt Engineering en el titular ni el extracto.")
            recommendations.append("Actualizar el titular (Headline) para incluir: 'Prompt Engineering | Aplicación de IA en Talento Humano y SST'.")
            recommendations.append("Agregar en el extracto 'Acerca de' (About) cómo utilizas ChatGPT, Claude o Gemini para optimizar el diseño de capacitaciones y el modelado de riesgos.")
            
        if not has_sst:
            issues.append("El perfil digital no proyecta fuertemente la Especialización en SST o Licencia vigente.")
            recommendations.append("Incluir explícitamente la especialización en SST y el número de tarjeta/licencia profesional en el extracto.")
            
        if not has_analytics:
            issues.append("Se identifican pocas menciones de Power BI o People Analytics.")
            recommendations.append("Incluir tableros de Power BI elaborados en UPTC dentro de la sección 'Destacado' (Featured) del perfil de LinkedIn.")

        # Overall profile score
        score = 65
        if has_sst: score += 10
        if has_analytics: score += 10
        if has_ai: score += 15
        
        return {
            "profile_url": self.profile_url,
            "overall_seo_score": min(100, score),
            "alignment": {
                "sst_aligned": has_sst,
                "analytics_aligned": has_analytics,
                "ai_aligned": has_ai
            },
            "findings": {
                "issues": issues,
                "recommendations": recommendations
            },
            "checklist": {
                "headline_has_target_keywords": has_sst and has_analytics,
                "about_has_email": "gmail" in about or "@" in about,
                "skills_listed_count": len(skills)
            }
        }

if __name__ == "__main__":
    monitor = LinkedInMonitorAgent()
    print(json.dumps(monitor.audit_profile(), indent=2, ensure_ascii=False))
