import os
import json

class ATSOptimizerAgent:
    def __init__(self, profile_path="data/career_profile.json"):
        self.profile_path = profile_path
        self.profile_data = self._load_profile()
        
    def _load_profile(self):
        if not os.path.exists(self.profile_path):
            return {}
        with open(self.profile_path, "r", encoding="utf-8") as f:
            return json.load(f)
            
    def get_optimized_cv(self, track_name):
        track_name = track_name.lower().replace(" ", "_")
        
        personal = self.profile_data.get("personal_info", {})
        name = personal.get("name", "Fabián Leonardo Cely Cely")
        email = personal.get("email", "fabian.cely0724@gmail.com")
        phone = personal.get("phone", "+57 311-334-0900")
        linkedin = personal.get("linkedin", "")
        
        # Optimize title and summary based on target track
        if "sst" in track_name:
            title = "Especialista en Seguridad y Salud en el Trabajo (SST) & Psicólogo Organizacional"
            summary = "Especialista en SST y Psicólogo Organizacional con amplia experiencia en la estructuración, auditoría e implementación del Sistema de Gestión de Seguridad y Salud en el Trabajo (SG-SST) bajo el Decreto 1072 y la Resolución 0312. Certificado como Auditor Interno ISO 45001 por ICONTEC. Experto en el diagnóstico de factores de Riesgo Psicosocial, bienestar laboral y diseño de planes de prevención de accidentalidad laboral basándose en analítica de datos (People Analytics)."
            exp_vafi = [
                "Liderar la formulación de planes de mitigación de riesgo psicosocial e intervenciones organizacionales para la gestión de personal en la UPTC.",
                "Estructuración de indicadores de ausentismo y costos de incapacidad en tableros de Power BI para sustentar decisiones preventivas de SST ante el Vicerrector Administrativo.",
                "Diseño y ejecución de auditorías internas del SG-SST alineadas con la norma ISO 45001 y los requisitos normativos del Ministerio de Trabajo en Colombia."
            ]
            exp_emtelco = [
                "Diseño e implementación del módulo de liderazgo preventivo y bienestar en la Escuela de Líderes Emtelco, capacitando a 480 supervisores a nivel nacional.",
                "Diagnóstico de necesidades de capacitación en seguridad conductual y salud mental, reduciendo los índices de rotación e insatisfacción laboral mediante programas dirigidos de clima.",
                "Coordinación de talleres y metodologías lúdico-pedagógicas para la prevención de enfermedades laborales y fortalecimiento del COPASST."
            ]
            keywords = ["SG-SST", "Decreto 1072", "Resolución 0312", "ISO 45001", "Riesgo Psicosocial", "COPASST", "Auditoría HSEQ", "Seguridad Conductual"]
            
        elif "analytics" in track_name or "people_analytics" in track_name:
            title = "People Analytics Specialist & Business Analyst (HR)"
            summary = "Magíster en Gestión Sostenible del Talento Humano y Psicólogo con enfoque analítico en People Analytics y Business Intelligence. Especialista en recopilar, modelar y analizar datos financieros y de personal utilizando Python, Power BI y Excel Avanzado. Apasionado por automatizar reportes de nómina, calcular tasas de absorción y costos de personal para respaldar la toma de decisiones estratégicas de la gerencia con datos medibles."
            exp_vafi = [
                "**Situación/Acción**: Procesamiento manual lento de reportes financieros y nómina en la Vicerrectoría. **Resultado (STAR)**: Diseñé e implementé tableros interactivos en Power BI y scripts de análisis exploratorio, reduciendo el tiempo de generación de informes de gestión de personal en un 40%.",
                "Estructuración de análisis predictivos de costos laborales y tasas de absorción de personal para sustentar el presupuesto anual de la institución.",
                "Modelado de datos de clima laboral y ausentismo utilizando métricas de People Analytics para identificar áreas críticas de intervención."
            ]
            exp_emtelco = [
                "**Situación/Acción**: Necesidad de estandarizar el entrenamiento de líderes en Emtelco. **Resultado (STAR)**: Creé la Escuela de Líderes virtual (17 cursos), capacitando y graduando a 480 líderes nacionales, lo cual movilizó los KPIs de Clima Organizacional y redujo la rotación temprana en 12%.",
                "Análisis cuantitativo de brechas de habilidades y diseño de evaluaciones del desempeño basadas en competencias.",
                "Control de indicadores de capacitación y efectividad del aprendizaje mediante métricas integradas."
            ]
            keywords = ["People Analytics", "Power BI", "Excel Avanzado", "Python", "SQL", "Modelado Financiero", "Métricas de HR", "Automatización de Reportes", "HR Analytics"]
            
        else: # Executive / HR Generalist
            title = "Director / Coordinador de Gestión Humana y Desarrollo Organizacional"
            summary = "Magíster en Gestión Sostenible del Talento Humano, Especialista en SST y Psicólogo Organizacional con más de 4 años de trayectoria impulsando la transformación cultural y de liderazgo en el sector público y privado. Experto en alinear las estrategias de capacitación, selección por competencias y seguridad laboral con los objetivos financieros y de crecimiento del negocio."
            exp_vafi = [
                "Brindar soporte estratégico a la alta gerencia (Vicerrectoría) para la toma de decisiones relativas a la planeación del talento humano, nómina y procesos técnicos de personal.",
                "Diseño y supervisión de proyectos de mejora en clima laboral, asegurando un ambiente de trabajo positivo y de alto rendimiento en equipos administrativos.",
                "Optimización de procesos internos mediante digitalización de reportes de control y análisis de estructura organizacional."
            ]
            exp_emtelco = [
                "Liderar la estrategia nacional de desarrollo de talento a través de la Escuela de Líderes Emtelco (1° y 2° cohorte), capacitando y certificando a 480 colaboradores.",
                "Asesoría directa a gerentes y líderes organizacionales para la identificación y plan de sucesión del talento clave.",
                "Monitoreo de evaluaciones de desempeño a gran escala y formulación de planes de desarrollo individual."
            ]
            keywords = ["Gestión del Talento", "Liderazgo", "Cultura Organizacional", "Clima Laboral", "Desarrollo Organizacional", "Gestión del Cambio", "Planeación Estratégica", "Socio Estratégico (HRBP)"]

        # Build Markdown Document
        cv_md = f"""# {name.upper()}
**{title}**
Contacto: {phone} | {email} | [LinkedIn]({linkedin}) | Tunja, Colombia

---

## PERFIL PROFESIONAL
{summary}

---

## COMPETENCIAS CLAVE & ATS KEYWORDS
* **Tecnológicas**: {', '.join(keywords[:4])}
* **Metodológicas**: {', '.join(keywords[4:])}
* **Idiomas**: Español (Nativo), Inglés (B2)

---

## EXPERIENCIA LABORAL

### **Analista - VAFI** | Universidad Pedagógica y Tecnológica de Colombia (UPTC)
*Periodo: 06/06/2023 - Actual*
* Jefatura: Luis Ángel Lara González (Vicerrector Administrativo y Financiero)
* **Logros y Funciones (Metodología STAR)**:
"""
        for bullet in exp_vafi:
            cv_md += f"  - {bullet}\n"
            
        cv_md += f"""
### **Psicólogo Desarrollo Humano** | EMTELCO CX & BPO
*Periodo: 17/06/2020 - 27/11/2022*
* Jefatura: Elvis Johan Amaya Velasquez
* **Logros y Funciones (Metodología STAR)**:
"""
        for bullet in exp_emtelco:
            cv_md += f"  - {bullet}\n"
            
        cv_md += """
---

## FORMACIÓN ACADÉMICA
* **Maestría en Gestión Sostenible del Talento Humano** | Universidad El Bosque (2023 - 2025)
* **Especialización en Seguridad y Salud en el Trabajo** | Universidad Santo Tomás de Aquino (2023)
* **Psicólogo** | Universidad Cooperativa de Colombia (2018 - 2022)

---

## CERTIFICACIONES Y FORMACIÓN COMPLEMENTARIA
* **Auditor Interno ISO 45001:2018 & Decreto 1072:2015** | ICONTEC (2023)
* **Diplomado en Gestión Integral de la Seguridad y Salud en el Trabajo** | Universidad Santo Tomás (2024)
* **Curso Sistema de Gestión SG-SST (50 horas)** | SENA (2023)
* **Diplomado Prevención del Suicidio** | ASCOFAPSI (2022)
"""
        
        # Write file to output folder
        output_dir = "output/optimized_cvs"
        os.makedirs(output_dir, exist_ok=True)
        out_path = f"{output_dir}/CV_{track_name}.md"
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(cv_md)
            
        return {
            "track": track_name,
            "title": title,
            "filepath": out_path,
            "content": cv_md
        }

if __name__ == "__main__":
    opt = ATSOptimizerAgent()
    res = opt.get_optimized_cv("people_analytics")
    print(f"Generated optimized CV for: {res['track']}")
    print(res["content"][:600])
