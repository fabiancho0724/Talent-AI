import os
import json

class HRTargetingAgent:
    def __init__(self):
        pass
        
    def get_track_guidelines(self):
        return {
            "track_name": "Gestión Humana y Talento Organizacional",
            "target_roles": [
                "HR Analyst", "HRBP (HR Business Partner)", "Talent Acquisition Specialist", 
                "Organizational Development Analyst", "Learning and Development Analyst",
                "Analista de Clima y Cultura", "Generalista de Recursos Humanos"
            ],
            "key_competencies": [
                "Evaluación del Clima y Cultura Organizacional",
                "Diseño de planes de capacitación presenciales y virtuales (LMS)",
                "Selección por competencias y Assessment Center",
                "Gestión del desempeño y planes de desarrollo individual (PDI)",
                "Procesos de onboarding y retención de talento clave"
            ],
            "cv_reinforcement_tips": [
                "Destacar en primer plano la creación de la Escuela de Líderes en Emtelco, indicando las cohortes y los 480 supervisores graduados.",
                "Hacer énfasis en la Maestría en Gestión Sostenible del Talento Humano como un diferencial estratégico.",
                "Utilizar terminología como 'Planificación Estratégica del Talento', 'ROI de Capacitación' y 'Employee Experience'."
            ],
            "interview_hot_topics": [
                "Diseño de programas de liderazgo alineados con la cultura organizacional.",
                "Estrategias de retención ante altos niveles de rotación (especialmente sector BPO/Call Centers).",
                "Metodologías cualitativas y cuantitativas para medir el impacto de capacitaciones."
            ]
        }

if __name__ == "__main__":
    agent = HRTargetingAgent()
    print(agent.get_track_guidelines()["track_name"])
