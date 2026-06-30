import os
import json

class LinkedInOptimizerAgent:
    def __init__(self, profile_path="data/linkedin_profile.json"):
        self.profile_path = profile_path
        self.profile_data = self._load_profile()
        
    def _load_profile(self):
        if not os.path.exists(self.profile_path):
            return {}
        with open(self.profile_path, "r", encoding="utf-8") as f:
            return json.load(f)
            
    def get_recommendations(self):
        # Generate target profiles
        headline_options = [
            "Psicólogo Organizacional | Magíster en Gestión Sostenible del Talento Humano | Especialista en SST | Auditor ISO 45001 | Power BI & People Analytics",
            "HR Business Partner (HRBP) | Especialista SG-SST | People Analytics & Business Analyst | Dirección de Talento Humano basado en Datos",
            "Coordinador de Seguridad y Salud en el Trabajo (SST) | Auditor HSEQ | Especialista en Riesgo Psicosocial y Bienestar Organizacional"
        ]
        
        about_optimized = """Apasionado por potenciar el talento organizacional mediante el equilibrio perfecto entre el bienestar humano, el estricto cumplimiento normativo en Seguridad y Salud en el Trabajo (SST), y la toma de decisiones basada en datos (People Analytics).

Como Psicólogo Organizacional, Magíster en Gestión Sostenible del Talento Humano y Especialista en SST (Auditor Interno ISO 45001 y Licencia vigente), cuento con una trayectoria liderando proyectos de alto impacto tanto en el sector público como en el privado.

🎯 LOGROS CLAVE:
• Escuela de Líderes (Emtelco CX & BPO): Creación e implementación virtual de la 1° y 2° cohorte, capacitando y graduando a 480 líderes organizacionales, lo que mejoró el clima laboral y disminuyó la rotación.
• Analítica UPTC (Sector Público): Optimización y automatización de reportes de nómina y costos de personal mediante Power BI y análisis exploratorio de datos, reduciendo tiempos operativos en un 40%.

🛠️ ÁREAS DE EXPERIENCIA:
• Sistemas de Gestión: SG-SST, Estándares Mínimos (Res 0312), Dec 1072, Auditorías Internas NTC ISO 45001.
• People Analytics: Dashboards en Power BI, Python, estructuración de KPIs de ausentismo, rotación y presupuestos de personal.
• Gestión Humana: Desarrollo Organizacional, Capacitación virtual LMS, Selección de personal por competencias, Clima laboral y Gestión del Cambio.

Conectemos o conversemos en 📧 fabian.cely0724@gmail.com"""

        experience_optimizations = [
            {
                "role": "Analista - VAFI (UPTC)",
                "before": "Llevar a cabo y evaluar labores tanto técnicas como administrativas vinculadas al personal... Elaborar informes financieros de gerencia, análisis de nómina y tasas de absorción.",
                "after": "• Lidero la automatización y modelado de datos de nómina y costos de personal mediante dashboards de Power BI, logrando un ahorro del 40% en tiempo de reportes para la Vicerrectoría.\n• Soporte analítico estratégico para la toma de decisiones organizacionales y análisis predictivo de tasas de absorción de personal."
            },
            {
                "role": "Psicólogo Desarrollo Humano (Emtelco)",
                "before": "Responsable de diseñar, implementar y evaluar programas de desarrollo del talento humano... capacitó y graduó a un total de 480 líderes.",
                "after": "• Diseñé e implementé la Escuela de Líderes virtual de Emtelco, formando y graduando a 480 supervisores de operación nacional, impactando positivamente en la retención del talento y clima laboral.\n• Diagnóstico y estructuración de planes de capacitación basados en brechas de desempeño por competencias."
            }
        ]
        
        seo_keywords = [
            "People Analytics", "SG-SST", "Decreto 1072", "Resolución 0312", "ISO 45001",
            "Riesgo Psicosocial", "COPASST", "HRBP", "Desarrollo Organizacional", "Clima Laboral",
            "Gestión del Talento", "Power BI", "Python para Recursos Humanos", "Auditoría HSEQ"
        ]
        
        banner_suggestions = "Diseñar una portada utilizando una paleta de colores corporativa (azul marino, turquesa, gris pizarra). Incluir tres palabras clave principales: 'TALENTO HUMANO', 'SEGURIDAD Y SALUD (SST)', 'PEOPLE ANALYTICS'. Agregar un ícono sutil de un gráfico estadístico o escudo de auditoría y tu correo de contacto principal en una tipografía elegante."
        
        return {
            "headlines": headline_options,
            "about": about_optimized,
            "experience": experience_optimizations,
            "seo_keywords": seo_keywords,
            "banner": banner_suggestions
        }

if __name__ == "__main__":
    opt = LinkedInOptimizerAgent()
    res = opt.get_recommendations()
    print("LinkedIn About Section Optimization:")
    print(res["about"][:300])
