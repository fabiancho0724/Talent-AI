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
        linkedin = personal.get("linkedin", "www.linkedin.com/in/fabianleonardocely0724")
        
        # Optimize title, summary, and experience based on target track, injecting AI skills
        if "sst" in track_name:
            title = "Especialista en Seguridad y Salud en el Trabajo (SST) & Psicólogo Organizacional (IA Innovación)"
            summary = "Especialista en SST y Psicólogo Organizacional con amplia experiencia en la estructuración, auditoría e implementación del Sistema de Gestión de Seguridad y Salud en el Trabajo (SG-SST) bajo el Decreto 1072 y la Resolución 0312. Licencia SST vigente y Tarjeta Profesional. Certificado como Auditor Interno ISO 45001 por ICONTEC. Innovador en SST mediante la integración de Inteligencia Artificial Generativa y Prompt Engineering para optimizar y automatizar capacitaciones interactivas del COPASST, prevención del riesgo psicosocial e indicadores en Power BI."
            exp_vafi = [
                "Diseño y ejecución de auditorías internas del SG-SST alineadas con la norma ISO 45001 y requisitos del Ministerio de Trabajo.",
                "Estructuración de indicadores de ausentismo y costos de SST mediante Power BI, automatizando la reportería en un 40%.",
                "Formulación de programas preventivos de Riesgo Psicosocial integrando metodologías de IA Generativa para la estructuración ágil de talleres conductuales."
            ]
            exp_emtelco = [
                "Implementación virtual de la Escuela de Líderes Emtelco (17 cursos), capacitando a 480 supervisores e impactando positivamente en clima y rotación.",
                "Diagnóstico de necesidades de capacitación en seguridad conductual y bienestar laboral, evaluando factores de riesgo psicosocial.",
                "Coordinación de talleres y metodologías lúdico-pedagógicas utilizando herramientas de IA para dinamizar el aprendizaje de normas de SST."
            ]
            keywords = ["SG-SST", "Decreto 1072", "Resolución 0312", "ISO 45001", "Riesgo Psicosocial", "Inteligencia Artificial en SST", "Prompt Engineering", "COPASST"]
            
        elif "analytics" in track_name or "people_analytics" in track_name:
            title = "People Analytics Specialist & Business Analyst (HR & IA)"
            summary = "Magíster en Gestión Sostenible del Talento Humano y Psicólogo con enfoque analítico en People Analytics y Business Intelligence. Especialista en la automatización de métricas de personal utilizando Python, Power BI y Prompt Engineering. Experto en estructurar tableros de nómina, calcular tasas de absorción y costos de personal, integrando modelos de Inteligencia Artificial para el análisis de sentimientos en encuestas de clima y automatización de reportes ejecutivos."
            exp_vafi = [
                "**Situación/Acción**: Procesamiento manual de reportes financieros y nómina en la UPTC. **Resultado (STAR)**: Diseñé e implementé tableros en Power BI y scripts de análisis exploratorio, automatizando reportes y reduciendo en un 40% el tiempo operativo para la Vicerrectoría.",
                "Modelado de presupuestos de personal y tasas de absorción institucional mediante tableros dinámicos.",
                "Implementación de flujos de análisis de datos de recursos humanos aplicando Prompt Engineering para el procesamiento semi-automático de reportes descriptivos de personal."
            ]
            exp_emtelco = [
                "**Situación/Acción**: Necesidad de estandarizar capacitación operativa en Emtelco. **Resultado (STAR)**: Diseñé la Escuela de Líderes virtual con 17 cursos estructurados, graduando a 480 supervisores y reduciendo la rotación temprana de personal en 12%.",
                "Estructuración de matrices de competencias organizacionales y análisis de brechas de habilidades con analítica de datos.",
                "Uso de asistentes de Inteligencia Artificial para acelerar el diseño de guías curriculares del programa de entrenamiento corporativo."
            ]
            keywords = ["People Analytics", "Power BI", "Python", "SQL", "Prompt Engineering", "Inteligencia Artificial Generativa", "Modelado Financiero", "Métricas de HR"]
            
        else: # Executive / HR Generalist
            title = "Jefe / Coordinador de Gestión Humana, SST y Transformación Digital"
            summary = "Magíster en Gestión Sostenible del Talento Humano, Especialista en SST y Psicólogo Organizacional con más de 4 años de trayectoria liderando procesos de recursos humanos y bienestar en el sector público y privado. Experto en dirigir estrategias de capacitación a gran escala, selección por competencias y sistemas SG-SST, incorporando Inteligencia Artificial (Prompt Engineering y automatización) para modernizar y optimizar la gestión del talento."
            exp_vafi = [
                "Soporte estratégico a la Vicerrectoría Administrativa y Financiera para la planeación del presupuesto del talento humano y control de nómina.",
                "Optimización de procesos de personal mediante la adopción de herramientas de analítica y asistentes de IA para el reclutamiento.",
                "Dirección de proyectos de mejora en clima organizacional y mitigación del riesgo psicosocial de forma integrada con el SG-SST."
            ]
            exp_emtelco = [
                "Estructuración nacional de la Escuela de Líderes de Emtelco (1° y 2° cohorte), capacitando y certificando a 480 mandos medios.",
                "Asesoría directa a líderes operativos para la alineación del desempeño de equipos con las metas de productividad del negocio.",
                "Modelado de planes de capacitación integrando tecnologías digitales y pedagogías ágiles."
            ]
            keywords = ["Gestión del Talento", "Liderazgo", "Cultura Organizacional", "Clima Laboral", "Inteligencia Artificial", "Transformación Digital", "SG-SST", "Gestión del Cambio"]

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
    res = opt.get_optimized_cv("sst")
    print(f"Generated optimized CV for: {res['track']}")
    print(res["content"][:600])
