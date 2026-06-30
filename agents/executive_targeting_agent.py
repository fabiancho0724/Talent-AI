import os
import json

class ExecutiveTargetingAgent:
    def __init__(self):
        pass
        
    def get_track_guidelines(self):
        return {
            "track_name": "Liderazgo Ejecutivo y Coordinación Estratégica",
            "target_roles": [
                "Coordinador de Gestión Humana", "Coordinador de SST", "Líder de Desarrollo Organizacional", 
                "Jefe de Talento Humano", "Jefe SST", "Consultor Senior Organizacional",
                "Director de Gestión Humana y SST"
            ],
            "key_executive_skills": [
                "Planeación estratégica del talento alineada al P&L / Presupuesto de la compañía.",
                "Gestión del cambio organizacional a gran escala.",
                "Liderazgo de equipos directivos e influencia sin autoridad.",
                "Socio de la alta dirección (Vicerrectorías / Gerencias) para la estructuración de políticas de personal."
            ],
            "cv_reinforcement_tips": [
                "Posicionar la Maestría como el principal acelerador ejecutivo en el CV.",
                "En la sección de UPTC, enfocar las funciones en el 'soporte técnico y administrativo a la Vicerrectoría Administrativa y Financiera en la toma de decisiones estratégicas'.",
                "Indicar el número de líderes formados (480) y cómo esto estructuró la sucesión gerencial y mandos medios de la empresa."
            ],
            "interview_hot_topics": [
                "Gestión de crisis y contingencias legales en SST y legislación laboral colombiana.",
                "Modelado de presupuestos de personal y planes de reducción/optimización de costos sin afectar el clima.",
                "Presentación de indicadores clave de recursos humanos (KPIs) ante juntas directivas y comités de gerencia."
            ]
        }

if __name__ == "__main__":
    agent = ExecutiveTargetingAgent()
    print(agent.get_track_guidelines()["track_name"])
