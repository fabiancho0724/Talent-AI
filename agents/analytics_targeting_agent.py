import os
import json

class AnalyticsTargetingAgent:
    def __init__(self):
        pass
        
    def get_track_guidelines(self):
        return {
            "track_name": "People Analytics & Business Analysis",
            "target_roles": [
                "People Analytics Analyst", "HR Analytics Specialist", "Business Analyst (HR)", 
                "BI Analyst", "Data Analyst - Recursos Humanos", "Strategic Planning Analyst",
                "Analista de Nómina e Indicadores Financieros"
            ],
            "technical_stack": [
                "Power BI (Estructuración de Dashboards, DAX, Power Query).",
                "Excel Avanzado (Tablas dinámicas, Macros, Power Pivot).",
                "Python (Pandas, Numpy para análisis exploratorio e inferencial).",
                "SQL (Consulta de bases de datos de personal y ERPs como SAP o Oracle - brecha recomendada)."
            ],
            "cv_reinforcement_tips": [
                "Corregir inmediatamente el typo 'Phyton' por 'Python' en la sección de PROGRAMAS.",
                "Enfatizar la experiencia en la UPTC analizando nómina, tasas de absorción de personal y presupuestos de personal.",
                "Describir proyectos específicos de automatización de informes que hayan reducido tiempos de procesamiento manual."
            ],
            "interview_hot_topics": [
                "Cómo estructurar un modelo de datos en Power BI para cruzar ausentismo laboral con clima organizacional.",
                "Cálculo de la tasa de rotación anualizada y costos asociados por salida de personal.",
                "Uso de Python para análisis predictivo o encuestas de satisfacción con procesamiento de lenguaje natural (NLP) básico."
            ]
        }

if __name__ == "__main__":
    agent = AnalyticsTargetingAgent()
    print(agent.get_track_guidelines()["track_name"])
