import os
import re

def scan_ats(cv_text, job_requirements):
    # Normalize texts
    cv_norm = cv_text.lower()
    
    # Check for spelling errors / warnings
    warnings = []
    # Check for the specific "Phyton" typo
    if "phyton" in cv_norm:
        warnings.append({
            "type": "Spelling Error",
            "message": "Encontrado typo 'Phyton' en la sección de herramientas. Debe corregirse a 'Python' para no perjudicar filtros automáticos.",
            "impact": "Alto"
        })
        
    # Check for basic contact info
    if not any(email in cv_norm for email in ["@", "email", "contacto"]):
        warnings.append({
            "type": "Missing Information",
            "message": "Falta correo electrónico o sección de contacto clara.",
            "impact": "Crítico"
        })
        
    # Calculate keyword match
    skills_in_job = [s.lower() for s in job_requirements.get("skills", [])]
    matched_skills = []
    missing_skills = []
    
    for skill in skills_in_job:
        # Simple word boundary check or substring match
        if re.search(r'\b' + re.escape(skill) + r'\b', cv_norm) or skill in cv_norm:
            matched_skills.append(skill)
        else:
            missing_skills.append(skill)
            
    # Score calculation
    total_skills = len(skills_in_job)
    skills_score = (len(matched_skills) / total_skills * 100) if total_skills > 0 else 100
    
    # Formatting scoring
    score = int(skills_score)
    # Deduct points for spelling/critical errors
    if warnings:
        score = max(0, score - (15 * len(warnings)))
        
    return {
        "score": score,
        "matched_keywords": matched_skills,
        "missing_keywords": missing_skills,
        "warnings": warnings
    }

if __name__ == "__main__":
    cv_content = """
    FABIÁN LEONARDO CELY CELY
    PSICÓLOGO ORGANIZACIONAL
    Programas: Excel, Power BI, Phyton, Word
    Skills: SG-SST, Riesgo Psicosocial, Liderazgo
    """
    job_reqs = {
        "skills": ["Power BI", "Python", "SQL", "SG-SST", "Liderazgo"]
    }
    
    result = scan_ats(cv_content, job_reqs)
    print("ATS Scan Result:")
    print(f"Score: {result['score']}/100")
    print(f"Matched: {result['matched_keywords']}")
    print(f"Missing: {result['missing_keywords']}")
    print(f"Warnings: {result['warnings']}")
