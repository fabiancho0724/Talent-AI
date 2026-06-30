import os
import json

class SSTTargetingAgent:
    def __init__(self):
        pass
        
    def get_track_guidelines(self):
        return {
            "track_name": "Seguridad y Salud en el Trabajo (SST)",
            "target_roles": [
                "Coordinador SST", "Profesional SST", "Consultor SST", 
                "Líder SG-SST", "Auditor SST", "Especialista HSE",
                "Profesional de Riesgo Psicosocial y Bienestar"
            ],
            "regulatory_checklist": [
                "Licencia SST vigente (Indispensable en Colombia para firmar SG-SST).",
                "Tarjeta Profesional de Psicólogo (Requerida para firmar diagnósticos de Riesgo Psicosocial).",
                "Curso de 50 horas del SG-SST actualizado (o renovación de 20 horas).",
                "Certificado de Auditor NTC ISO 45001 (Deseable para grandes constructoras o manufactureras)."
            ],
            "cv_reinforcement_tips": [
                "Indicar explícitamente en el perfil el número de Licencia SST y Tarjeta Profesional.",
                "En la experiencia en la UPTC, detallar el apoyo en la prevención de riesgos y comités como el COPASST y COCOLA.",
                "Usar verbos de acción relacionados con 'Asegurar el cumplimiento legal', 'Auditar estándares mínimos' e 'Investigar incidentes'."
            ],
            "interview_hot_topics": [
                "Cómo abordar una visita de inspección del Ministerio del Trabajo.",
                "Estructuración de indicadores de ausentismo por enfermedad general y laboral.",
                "Manejo de la batería de Riesgo Psicosocial oficial en Colombia."
            ]
        }

if __name__ == "__main__":
    agent = SSTTargetingAgent()
    print(agent.get_track_guidelines()["track_name"])
