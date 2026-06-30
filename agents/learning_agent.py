import os
import json
from agents.skills_gap_agent import SkillsGapAgent

class LearningAgent:
    def __init__(self, profile_path="data/career_profile.json"):
        self.profile_path = profile_path
        self.gap_agent = SkillsGapAgent(profile_path)
        
    def get_course_recommendations(self):
        gaps = self.gap_agent.analyze_gaps()
        
        # Structure recommendations based on identified gaps and required learning paths
        recommendations = [
            {
                "topic": "SQL para Análisis de Datos de Recursos Humanos",
                "reason": "Requisito recurrente en vacantes de People Analytics para la extracción directa de datos de nómina y ausentismo.",
                "difficulty": "Principiante - Intermedio",
                "recommended_platforms": ["Coursera (SQL for Data Science)", "Udemy", "Platzi"],
                "duration": "20-30 horas",
                "priority": "Alta"
            },
            {
                "topic": "Python Avanzado & Pandas para People Analytics",
                "reason": "Para corregir el typo de 'Phyton' y consolidar el procesamiento de encuestas de clima y modelos de predicción de rotación.",
                "difficulty": "Intermedio",
                "recommended_platforms": ["Kaggle (Pandas course)", "DataCamp", "FreeCodeCamp"],
                "duration": "40 horas",
                "priority": "Crítica"
            },
            {
                "topic": "People Analytics: Indicadores Estratégicos de HR",
                "reason": "Alianza metodológica de tu Maestría en Gestión del Talento Humano con modelos de medición de ROI de capacitación.",
                "difficulty": "Intermedio",
                "recommended_platforms": ["LinkedIn Learning (HR Analytics)", "AIHR (Academy to Innovate HR)"],
                "duration": "15 horas",
                "priority": "Alta"
            },
            {
                "topic": "IA Aplicada a la Gestión del Talento y Automatización",
                "reason": "Aprender a integrar herramientas de IA en procesos de reclutamiento (ATS) y redacción de planes de capacitación.",
                "difficulty": "Principiante",
                "recommended_platforms": ["Microsoft Learn", "Google Cloud Skills Boost"],
                "duration": "10 horas",
                "priority": "Media"
            },
            {
                "topic": "Gestión del Riesgo Psicosocial Avanzado (Batería MinTrabajo)",
                "reason": "Vital para consolidar tu oferta de valor como Psicólogo especialista en SST en el mercado colombiano.",
                "difficulty": "Avanzado",
                "recommended_platforms": ["Colegio Colombiano de Psicólogos (Colpsic)", "Positiva Educa"],
                "duration": "20 horas",
                "priority": "Alta"
            },
            {
                "topic": "HSE Internacional (Certificación NEBOSH IGC)",
                "reason": "Te abrirá las puertas a postulaciones internacionales y corporaciones multinacionales del sector petrolero, logístico o manufacturero.",
                "difficulty": "Avanzado / Exigente",
                "recommended_platforms": ["British Safety Council", "Institutos avalados por NEBOSH"],
                "duration": "80-100 horas",
                "priority": "Baja-Media (Proyecto a mediano plazo)"
            }
        ]
        
        return recommendations

if __name__ == "__main__":
    agent = LearningAgent()
    recs = agent.get_course_recommendations()
    for r in recs[:2]:
        print(f"* Course: {r['topic']} - Priority: {r['priority']}")
