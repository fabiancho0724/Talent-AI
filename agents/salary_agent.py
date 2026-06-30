import os
from scripts.salary_benchmark import get_salary_benchmark

class SalaryAgent:
    def __init__(self, target_min=4500000, target_max=8000000):
        self.target_min = target_min
        self.target_max = target_max
        
    def evaluate_offer(self, role, offered_salary, location="Colombia"):
        bench = get_salary_benchmark(role, location)
        
        # Calculate ratio
        comp_ratio = int((offered_salary / bench["median"]) * 100) if bench["median"] > 0 else 100
        
        status = "Bajo el mercado"
        if offered_salary >= bench["max"]:
            status = "Excelente (Sobre el percentil 90)"
        elif offered_salary >= bench["median"]:
            status = "Competitivo (En rango medio-alto)"
        elif offered_salary >= bench["min"]:
            status = "Aceptable (Rango bajo)"
            
        fit_expectations = offered_salary >= self.target_min
        
        negotiation_leverage = []
        # Leverage points based on Fabián's CV
        negotiation_leverage.append("Magíster en Gestión Sostenible del Talento Humano (aporta valor estratégico a largo plazo).")
        negotiation_leverage.append("Licencia SST vigente y Certificación ICONTEC ISO 45001 (ahorra costos de consultoría externa).")
        negotiation_leverage.append("Habilidades técnicas en Power BI y Python (capacidad de People Analytics de entrega inmediata).")
        
        return {
            "role": role,
            "location": location,
            "offered": offered_salary,
            "currency": bench["currency"],
            "market_benchmark": bench,
            "comp_ratio_percent": comp_ratio,
            "market_standing": status,
            "fits_user_expectations": fit_expectations,
            "leverage_points": negotiation_leverage
        }
        
    def generate_negotiation_script(self, company, role, offered_salary, target_salary):
        email_draft = f"""Asunto: Agradecimiento de oferta y propuesta de ajuste salarial - {role}

Estimado/a Equipo de Selección de {company},

Quiero expresar mi sincero agradecimiento por la oferta laboral formal que me han extendido para incorporarme como {role}. Me entusiasma enormemente la posibilidad de sumarme a su organización y aportar al cumplimiento de sus objetivos de gestión humana y seguridad laboral.

He analizado con detalle la propuesta económica de ${offered_salary:,.0f} mensuales. Considerando los requerimientos técnicos del rol, mi formación de Maestría en Gestión del Talento Humano, y mis certificaciones en SST como Auditor Interno ISO 45001 y manejo de herramientas de People Analytics (Power BI/Python), me gustaría proponerles evaluar la posibilidad de ajustar la compensación mensual a un rango de ${target_salary:,.0f} mensuales.

Considero que mi perfil interdisciplinar me permitirá estructurar procesos integrados de prevención de riesgos y análisis de datos de personal de manera inmediata, eliminando la necesidad de incurrir en asesorías externas para el cumplimiento del SG-SST (Dec 1072/Res 0312).

Espero que podamos conversar sobre esta alternativa. Quedo plenamente a su disposición para acordar una breve llamada o reunión.

Cordialmente,

Fabián Leonardo Cely Cely
Psicólogo Organizacional, Especialista SST & Magíster
Celular: +57 305-487-5586
"""
        return {
            "email_draft": email_draft,
            "verbal_pitch": f"Agradezco enormemente la oferta, me motiva mucho el proyecto en {company}. Teniendo en cuenta que aporto doble titulación en Psicología y Especialización en SST, además de Maestría y el perfil analítico de People Analytics, me gustaría saber si existe margen de negociación para acercar la cifra a los ${target_salary:,.0f} COP mensuales."
        }

if __name__ == "__main__":
    agent = SalaryAgent()
    evaluation = agent.evaluate_offer("Coordinador de SST", 5500000)
    print(f"Salary comp ratio: {evaluation['comp_ratio_percent']}%")
    script = agent.generate_negotiation_script("Constructora Bolívar", "Coordinador de SST", 4500000, 5500000)
    print(script["verbal_pitch"])
