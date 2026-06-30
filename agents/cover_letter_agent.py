import os
import json

class CoverLetterAgent:
    def __init__(self, profile_path="data/career_profile.json"):
        self.profile_path = profile_path
        self.profile = self._load_profile()
        
    def _load_profile(self):
        if not os.path.exists(self.profile_path):
            return {}
        with open(self.profile_path, "r", encoding="utf-8") as f:
            return json.load(f)
            
    def generate_cover_letter(self, job, track_name):
        personal = self.profile.get("personal_info", {})
        name = personal.get("name", "Fabián Leonardo Cely Cely")
        email = personal.get("email", "fabian.cely0724@gmail.com")
        phone = personal.get("phone", "+57 311-334-0900")
        
        company = job.get("company", "Empresa Objetivo")
        title = job.get("title", "Cargo Objetivo")
        job_skills = job.get("requirements", {}).get("skills", [])
        
        # Structure letter body based on track
        if "sst" in track_name.lower():
            pitch = f"Mi formación como Especialista en SST (Universidad Santo Tomás) y Psicólogo, sumada a mi certificación como Auditor Interno ISO 45001 (ICONTEC) y curso de 50 horas del SENA, me brindan una perspectiva única para liderar el SG-SST en {company}. En mi trayectoria, he estructurado planes preventivos y liderado comités COPASST logrando la sensibilización de equipos y movilizando indicadores clave de bienestar laboral y disminución de riesgos laborales."
        elif "analytics" in track_name.lower():
            pitch = f"Como Magíster en Gestión Sostenible del Talento Humano (Universidad El Bosque) y apasionado por People Analytics, he desarrollado competencias analíticas avanzadas utilizando Power BI y Python. En mi cargo actual en la UPTC, automaticé y estructuré el análisis financiero de nómina y costos de personal, logrando optimizar en un 40% el tiempo de procesamiento y reporte gerencial para la toma de decisiones basada en evidencia."
        else: # HR/Executive
            pitch = f"A lo largo de mi carrera en gestión humana y desarrollo organizacional, he diseñado estrategias para maximizar el desempeño y clima en los equipos. Como creador de la Escuela de Líderes en Emtelco CX & BPO, logré formar y graduar a 480 líderes organizacionales en 17 cursos virtuales estructurados por mí, lo cual impactó directamente en el clima organizacional y la retención del talento."
            
        letter = f"""# CARTA DE PRESENTACIÓN PROFESIONAL

**De**: {name}
**Contacto**: {phone} | {email}
**Para**: Equipo de Selección de {company}
**Asunto**: Postulación para la vacante de **{title}**

Estimado equipo de selección de {company},

Le escribo para manifestar mi fuerte interés en la vacante de **{title}** publicada recientemente. Sigo de cerca la trayectoria de su organización y considero que mi perfil como Psicólogo Organizacional, con Maestría en Gestión Sostenible del Talento Humano y Especialización en SST, se alinea perfectamente con los desafíos del cargo.

{pitch}

Me entusiasma la posibilidad de aportar mis conocimientos en metodologías STAR, análisis cuantitativo de talento y cumplimiento normativo a {company}. Sé que mi enfoque interdisciplinar —que une la psicología, la seguridad laboral y la analítica de datos— será de gran valor para su equipo de recursos humanos.

Agradezco de antemano su tiempo para revisar mi candidatura y adjunto mi CV optimizado para los requerimientos de la vacante. Estaré muy atento a la posibilidad de sostener una entrevista para conversar en detalle sobre cómo puedo contribuir a sus metas organizacionales.

Cordialmente,

**{name}**
Psicólogo Organizacional, Especialista en SST & Magíster en Gestión del Talento
"""
        
        # Write letter to output folder
        filename = f"Carta_Presentacion_Fabian_Cely_{company.replace(' ', '_')}.md"
        output_dir = "output/cover_letters"
        os.makedirs(output_dir, exist_ok=True)
        out_path = os.path.join(output_dir, filename)
        
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(letter)
            
        return {
            "status": "success",
            "filename": filename,
            "filepath": out_path,
            "content": letter
        }

if __name__ == "__main__":
    agent = CoverLetterAgent()
    mock_job = {
        "title": "Coordinador SST",
        "company": "Constructora Bolívar",
        "requirements": {
            "skills": ["SG-SST", "ISO 45001", "Riesgo Psicosocial"]
        }
    }
    res = agent.generate_cover_letter(mock_job, "sst")
    print(f"Letter generated at: {res['filepath']}")
    print(res["content"][:300])
