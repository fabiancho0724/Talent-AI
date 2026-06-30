import os
import json

class CareerCoachAgent:
    def __init__(self, profile_path="data/career_profile.json"):
        self.profile_path = profile_path
        
    def get_coach_advice(self):
        advice = {
            "strategic_summary": "Fabián, tienes un perfil híbrido sumamente valioso en el mercado laboral actual de Colombia y Latinoamérica: combinas la empatía e interpretación humana (Psicología) con la rigurosidad normativa de cumplimiento (SST) y el modelado técnico financiero/estadístico (People Analytics / Excel Avanzado / Python). Tu principal reto es no diluirte en el mercado como un generalista de recursos humanos, sino presentarte como un especialista estratégico capaz de optimizar costos de personal y mitigar riesgos normativos al mismo tiempo.",
            "pillars_recommendations": [
                {
                    "pillar": "Seguridad y Salud en el Trabajo (SST)",
                    "action": "Destaca tu licencia SST y tu tarjeta profesional de psicólogo. Enfatiza que puedes encargarte integralmente de las auditorías ISO 45001 y del diseño de los programas de Prevención de Riesgo Psicosocial de acuerdo con la normatividad colombiana, lo cual representa un ahorro directo para las empresas.",
                    "priority": "Alta"
                },
                {
                    "pillar": "People Analytics y Planeación",
                    "action": "Corrige el error de escritura de 'Python' ('Phyton') en tu CV. Al postularte a cargos analíticos, resalta tu experiencia en la UPTC optimizando reportes de nómina y costos mediante Power BI. Tu meta de aprendizaje a corto plazo debe ser consolidar bases de datos (SQL).",
                    "priority": "Crítica"
                },
                {
                    "pillar": "Liderazgo y Clima (HRBP)",
                    "action": "Sustenta tu capacidad de liderazgo usando tu logro de Emtelco: la Escuela de Líderes virtual con 480 supervisores entrenados. Este es tu mejor caso de éxito de desarrollo organizacional y retención de talento a escala.",
                    "priority": "Alta"
                }
            ],
            "career_mindset_tips": [
                "**Posicionamiento de valor**: Nunca expliques solo lo que 'hacías' (funciones), explica siempre el 'impacto de lo que hiciste' (ahorro de tiempo, mitigación de multas, número de graduados).",
                "**Networking**: Conecta en LinkedIn con Directores de HSEQ y Gerentes de Gestión Humana en los sectores de BPO, Construcción y Tecnología en Colombia.",
                "**Inglés**: Aprovecha tu nivel B2 de inglés para postularte a cargos híbridos o remotos en multinacionales que tengan presencia en LATAM, donde los salarios duplican el promedio local."
            ]
        }
        return advice

if __name__ == "__main__":
    coach = CareerCoachAgent()
    print(coach.get_coach_advice()["strategic_summary"])
