import os
import json

class InterviewAgent:
    def __init__(self, interviews_path="data/interviews.json"):
        self.interviews_path = interviews_path
        
    def get_questions_for_track(self, track_name):
        track_lower = track_name.lower()
        
        # Define high-fidelity professional interview questions
        if "sst" in track_lower:
            return [
                {
                    "id": "Q_SST_01",
                    "question": "¿Cómo estructuraría usted la transición de los estándares mínimos de la Resolución 0312 para una empresa de construcción o servicio de alto riesgo?",
                    "intent": "Evaluar conocimiento normativo real, plan de trabajo anual y priorización de estándares.",
                    "star_guideline": "Mencione el Decreto 1072, las auditorías ISO 45001 y cómo clasificaría los estándares de acuerdo a la cantidad de trabajadores y clase de riesgo."
                },
                {
                    "id": "Q_SST_02",
                    "question": "Describa una situación en la que tuvo que investigar un accidente de trabajo de alta complejidad. ¿Qué metodología usó y qué acciones correctivas implementó?",
                    "intent": "Evaluar competencias prácticas de investigación, aplicación de árbol de causas o Espina de Ishikawa.",
                    "star_guideline": "Utilice la estructura STAR. Explique la situación (accidente), la tarea (reunir comité COPASST), la acción (método de los 5 porqués) y el resultado (cero recurrencia)."
                },
                {
                    "id": "Q_SST_03",
                    "question": "¿Cómo integraría el diagnóstico de Riesgo Psicosocial con el plan de Bienestar Laboral y el Clima Organizacional?",
                    "intent": "Evaluar la visión integral de Psicología Organizacional y SST.",
                    "star_guideline": "Explique el uso de la batería del Ministerio, el análisis de datos cuantitativos y cómo alinear las capacitaciones de líderes con factores intra y extralaborales."
                }
            ]
        elif "analytics" in track_lower:
            return [
                {
                    "id": "Q_ANA_01",
                    "question": "¿Cómo diseñaría usted un dashboard en Power BI para el análisis de costos de personal y análisis de nómina en una organización con alta variabilidad de contrataciones?",
                    "intent": "Evaluar capacidad técnica de BI, modelado de datos y visualización financiera.",
                    "star_guideline": "Explique de dónde extrae las fuentes de datos, cómo estructura las relaciones (tabla de hechos de nómina y dimensiones de empleados) y qué métricas clave (costo por colaborador, tasas de absorción) incluiría."
                },
                {
                    "id": "Q_ANA_02",
                    "question": "El gerente le solicita explicar por qué la tasa de rotación (turnover) ha incrementado un 15% en el último trimestre. ¿Cómo abordaría este análisis utilizando Python y datos de la empresa?",
                    "intent": "Evaluar destreza técnica de People Analytics y análisis exploratorio de datos.",
                    "star_guideline": "Comente el uso de pandas para limpieza, análisis de correlación entre encuestas de salida y área de trabajo, y presentación visual de hallazgos estadísticos."
                },
                {
                    "id": "Q_ANA_03",
                    "question": "En su CV menciona que optimizó los informes financieros de nómina en la UPTC. ¿Qué herramientas utilizó y cuál fue el impacto exacto en el tiempo de procesamiento?",
                    "intent": "Validación de logros del CV original.",
                    "star_guideline": "Explique el paso de procesamiento manual a consultas dinámicas, logrando reducir el tiempo operativo en un 40%."
                }
            ]
        else: # HR BP & Executive
            return [
                {
                    "id": "Q_HR_01",
                    "question": "En Emtelco usted creó la Escuela de Líderes graduando a 480 supervisores. ¿Cómo gestionó la resistencia al cambio inicial de los líderes operativos ante la capacitación virtual?",
                    "intent": "Evaluar competencias de gestión del cambio, negociación y comunicación asertiva.",
                    "star_guideline": "Mencione cómo alineó la capacitación con sus incentivos de desempeño diarios, la co-creación de cursos y el soporte continuo."
                },
                {
                    "id": "Q_HR_02",
                    "question": "¿Cómo estructuraría una intervención integral de Clima Organizacional en una empresa que reporta un índice general de satisfacción de solo el 55%?",
                    "intent": "Evaluar metodología de diagnóstico e intervención de clima a gran escala.",
                    "star_guideline": "Proponga una ruta: focus groups cualitativos, planes de acción de líderes locales, talleres de retroalimentación y seguimiento periódico de metas."
                }
            ]
            
    def evaluate_answer(self, question_id, user_answer):
        # Heuristic scoring of answer based on length and presence of STAR framework keywords
        answer_lower = user_answer.lower()
        
        words = len(user_answer.split())
        if words < 15:
            score = 40
            feedback = "La respuesta es demasiado corta. Intente aplicar el modelo STAR (Situación, Tarea, Acción, Resultado) explicando detalladamente el contexto y las métricas."
        else:
            # Check for STAR indicators
            has_situation = any(w in answer_lower for w in ["situación", "contexto", "caso", "empresa", "cuando", "estaba"])
            has_action = any(w in answer_lower for w in ["acción", "hice", "diseñé", "lideré", "implementé", "apliqué"])
            has_result = any(w in answer_lower for w in ["resultado", "logré", "redujo", "graduó", "porcentaje", "%", "impacto"])
            
            indicators_count = sum([has_situation, has_action, has_result])
            
            if indicators_count == 3:
                score = 95
                feedback = "Excelente respuesta. Estructuró claramente el contexto (Situación), detalló sus acciones directas (Acción) y demostró un impacto medible o resultado de negocio (Resultado). ¡Siga así!"
            elif indicators_count == 2:
                score = 75
                feedback = "Buena respuesta. Sin embargo, puede mejorarla. Asegúrese de incluir resultados cuantitativos (ej. porcentajes de mejora, número de personas beneficiadas) o detallar más las acciones que usted tomó personalmente."
            else:
                score = 60
                feedback = "Respuesta aceptable pero muy conceptual o teórica. Intente narrar una historia real de su experiencia en lugar de hablar de forma abstracta."
                
        return {
            "score": score,
            "feedback": feedback,
            "star_checklist": {
                "situation_explained": has_situation if words >= 15 else False,
                "action_detailed": has_action if words >= 15 else False,
                "result_quantified": has_result if words >= 15 else False
            }
        }

if __name__ == "__main__":
    agent = InterviewAgent()
    qs = agent.get_questions_for_track("sst")
    print(f"Loaded {len(qs)} questions for SST track.")
    
    mock_ans = "En mi anterior empleo, cuando tuvimos un incremento de incapacidades por riesgo físico, lideré una auditoría del SG-SST junto al COPASST. Implementamos pausas activas personalizadas y rediseñamos los puestos de trabajo. Como resultado, logramos reducir el ausentismo laboral en un 22% al cabo de seis meses."
    eval_res = agent.evaluate_answer("Q_SST_01", mock_ans)
    print(f"Feedback Score: {eval_res['score']}/100")
    print(f"Coaching Feedback: {eval_res['feedback']}")
