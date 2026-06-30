import os
import sys
import json
import streamlit as st
import pandas as pd
import yaml
import plotly.graph_objects as go

# Ensure project root is in sys.path so agents can be imported properly
root_path = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if root_path not in sys.path:
    sys.path.insert(0, root_path)

# Import specialized agents and scripts
from agents.career_dna_agent import CareerDNAAgent
from agents.cv_analyzer_agent import CVAnalyzerAgent
from agents.ats_optimizer_agent import ATSOptimizerAgent
from agents.linkedin_optimizer_agent import LinkedInOptimizerAgent
from agents.job_scraper_agent import JobScraperAgent
from agents.job_matching_agent import JobMatchingAgent
from agents.application_agent import ApplicationAgent
from agents.interview_agent import InterviewAgent
from agents.salary_agent import SalaryAgent
from agents.career_coach_agent import CareerCoachAgent
from agents.skills_gap_agent import SkillsGapAgent
from agents.learning_agent import LearningAgent
from agents.sst_targeting_agent import SSTTargetingAgent
from agents.hr_targeting_agent import HRTargetingAgent
from agents.analytics_targeting_agent import AnalyticsTargetingAgent
from agents.executive_targeting_agent import ExecutiveTargetingAgent

# Page configuration
st.set_page_config(
    page_title="TALENT AI AUTOPILOT ULTRA ENTERPRISE",
    page_icon="💼",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom premium CSS styling (dark mode, glassmorphism, fonts, transitions)
st.markdown("""
<style>
    /* Global body changes */
    .stApp {
        background: radial-gradient(circle at top right, #0d1b2a, #0b0c10);
        font-family: 'Inter', 'Outfit', sans-serif;
        color: #e0e6ed;
    }
    
    /* Main title layout */
    .main-title {
        font-size: 2.8rem;
        font-weight: 900;
        background: linear-gradient(135deg, #00d2ff, #0072ff);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0.2rem;
        text-shadow: 0 0 10px rgba(0, 210, 255, 0.2);
    }
    
    .subtitle {
        font-size: 1.15rem;
        color: #8892b0;
        margin-bottom: 2rem;
        font-weight: 300;
    }
    
    /* Card design with glassmorphism & hover transitions */
    .job-card {
        background: rgba(23, 29, 38, 0.65);
        backdrop-filter: blur(12px);
        -webkit-backdrop-filter: blur(12px);
        border: 1px solid rgba(255, 255, 255, 0.06);
        border-radius: 12px;
        padding: 1.6rem;
        margin-bottom: 1.5rem;
        box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.25);
        transition: all 0.3s cubic-bezier(0.25, 0.8, 0.25, 1);
    }
    
    .job-card:hover {
        transform: translateY(-4px);
        border-color: rgba(0, 210, 255, 0.35);
        box-shadow: 0 12px 40px 0 rgba(0, 210, 255, 0.12);
        background: rgba(23, 29, 38, 0.8);
    }
    
    .metric-card {
        background: rgba(30, 41, 59, 0.5);
        border-radius: 10px;
        padding: 1.3rem;
        border: 1px solid rgba(255, 255, 255, 0.05);
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.1);
        margin-bottom: 1rem;
    }
    
    /* SWOT Headers */
    .swot-header {
        font-size: 1.25rem;
        font-weight: 800;
        color: #ffffff;
        margin-bottom: 0.8rem;
        text-align: center;
        padding: 0.5rem;
        border-radius: 6px;
        letter-spacing: 1px;
    }
    
    .timeline-phase {
        border-left: 3px solid #00d2ff;
        padding-left: 1.8rem;
        margin-bottom: 1.8rem;
        position: relative;
    }
    
    .timeline-phase::before {
        content: '';
        width: 12px;
        height: 12px;
        background: #00d2ff;
        border-radius: 50%;
        position: absolute;
        left: -8px;
        top: 6px;
        box-shadow: 0 0 8px #00d2ff;
    }
    
    /* Badges */
    .match-badge {
        padding: 0.35rem 0.75rem;
        border-radius: 30px;
        font-size: 0.85rem;
        font-weight: 800;
        text-align: center;
        display: inline-block;
        box-shadow: 0 2px 5px rgba(0,0,0,0.2);
    }
</style>
""", unsafe_allow_html=True)

# Helper function to generate gauge charts
def make_gauge_chart(score, title):
    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=score,
        domain={'x': [0, 1], 'y': [0, 1]},
        title={'text': title, 'font': {'size': 16, 'color': '#ffffff', 'family': 'Arial'}, 'align': 'center'},
        gauge={
            'axis': {'range': [0, 100], 'tickwidth': 1, 'tickcolor': "#8892b0", 'ticklen': 4},
            'bar': {'color': "q", 'thickness': 0.15}, # invisible or matches main color
            'bgcolor': "rgba(0,0,0,0)",
            'borderwidth': 2,
            'bordercolor': "#2d3748",
            'steps': [
                {'range': [0, 60], 'color': '#e63946'},     # Red
                {'range': [60, 80], 'color': '#f1a7a6'},    # Pink-orange
                {'range': [80, 90], 'color': '#457b9d'},    # Blue
                {'range': [90, 100], 'color': '#2a9d8f'}    # Teal green
            ],
        }
    ))
    
    # Custom colored indicator bar
    fig.update_traces(gauge_bar_color='#00d2ff')
    
    fig.update_layout(
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        font={'color': "#ffffff"},
        height=150,
        margin=dict(l=15, r=15, t=40, b=10)
    )
    return fig

# Initialization of agents
@st.cache_resource
def get_agents():
    return {
        "dna": CareerDNAAgent(),
        "analyzer": CVAnalyzerAgent(),
        "optimizer": ATSOptimizerAgent(),
        "linkedin": LinkedInOptimizerAgent(),
        "scraper": JobScraperAgent(),
        "matching": JobMatchingAgent(),
        "applications": ApplicationAgent(),
        "interview": InterviewAgent(),
        "salary": SalaryAgent(),
        "coach": CareerCoachAgent(),
        "gap": SkillsGapAgent(),
        "learning": LearningAgent(),
        "sst_target": SSTTargetingAgent(),
        "hr_target": HRTargetingAgent(),
        "analytics_target": AnalyticsTargetingAgent(),
        "executive_target": ExecutiveTargetingAgent()
    }

agents = get_agents()

# Sidebar Setup
st.sidebar.markdown("<h2 style='text-align: center; color: #00d2ff;'>TALENT AI AUTOPILOT</h2>", unsafe_allow_html=True)
st.sidebar.markdown("<div style='text-align: center;'><img src='https://img.icons8.com/color/144/checked-user-male--v1.png' width='100'></div>", unsafe_allow_html=True)

profile_data = agents["dna"].profile_data
personal_info = profile_data.get("personal_info", {})

st.sidebar.markdown(f"👤 **Candidato:** {personal_info.get('name', 'Candidato')}")
st.sidebar.markdown(f"💼 **Perfil:** {personal_info.get('title', 'Especialista')[:45]}...")
st.sidebar.markdown(f"📧 **Email:** {personal_info.get('email', '')}")
st.sidebar.markdown(f"📞 **Móvil:** {personal_info.get('phone', '')}")
st.sidebar.markdown(f"🔗 **LinkedIn:** {personal_info.get('linkedin', '')}")

st.sidebar.markdown("---")

# ==================== INTERACTIVE FILTER TOOLS IN SIDEBAR ====================
st.sidebar.markdown("<h3 style='color: #00d2ff;'>🔍 Herramientas de Filtro</h3>", unsafe_allow_html=True)

# 1. Search Query
search_query = st.sidebar.text_input("Buscar cargo o empresa:", "", placeholder="Ej: SST, Analytics, Rappi...")

# 2. Tracks Filter
selected_tracks = st.sidebar.multiselect(
    "Filtrar por Track:",
    ["SST", "People Analytics / BI", "HR BP", "Executive"],
    default=["SST", "People Analytics / BI", "HR BP", "Executive"]
)

# 3. Modality Filter
selected_modalities = st.sidebar.multiselect(
    "Filtrar por Modalidad:",
    ["Remoto", "Híbrido", "Presencial"],
    default=["Remoto", "Híbrido", "Presencial"]
)

# 4. Salary Filter Slider
min_sal, max_sal = st.sidebar.slider(
    "Filtrar Rango Salarial (COP):",
    min_value=2000000,
    max_value=12000000,
    value=(3000000, 10000000),
    step=500000,
    format="$%d"
)

# Main Content Header
st.markdown("<h1 class='main-title'>TALENT AI AUTOPILOT ULTRA ENTERPRISE</h1>", unsafe_allow_html=True)
st.markdown("<p class='subtitle'>Ecosistema Inteligente de Empleabilidad, Headhunting y Optimización Curricular</p>", unsafe_allow_html=True)

# Tabs definitions
tabs = st.tabs([
    "📈 Career DNA", 
    "🔍 CV ATS Analyzer", 
    "⚙️ CV ATS Optimizer", 
    "🔗 LinkedIn Optimizer", 
    "💼 Buscador de Empleos", 
    "📬 Seguimiento de Postulaciones", 
    "🎙️ Simulador de Entrevistas", 
    "🧠 Coaching & Crecimiento"
])

# ==================== TAB 1: CAREER DNA ====================
with tabs[0]:
    st.header("Mapa de ADN Profesional (Career DNA Map)")
    dna = agents["dna"].generate_dna_map()
    
    col1, col2, col3 = st.columns([1, 1, 1])
    with col1:
        st.subheader("Pilares Profesionales")
        for pillar in dna["professional_dna"]["core_pillars"]:
            st.info(f"🔹 {pillar}")
    with col2:
        st.subheader("Métricas de Carrera")
        st.metric(label="Experiencia Total", value=f"{dna['professional_dna']['experience_years']} Años")
        st.metric(label="Nivel de Idioma", value=dna["professional_dna"]["english_level"])
    with col3:
        st.subheader("Rutas de Compensación (COP)")
        for role, sal in dna["salary_route"]["roles"].items():
            st.write(f"**{role}:** `{sal}`")
            
    st.markdown("---")
    st.subheader("Matriz DOFA Personalizada")
    
    swot1, swot2 = st.columns(2)
    with swot1:
        st.markdown("<div class='swot-header' style='background: linear-gradient(90deg, #1b4d3e, #2e7d32);'>FORTALEZAS</div>", unsafe_allow_html=True)
        for s in dna["swot"]["strengths"]:
            st.write(f"✅ {s}")
            
        st.markdown("<div class='swot-header' style='background: linear-gradient(90deg, #6d4c41, #8d6e63);'>OPORTUNIDADES</div>", unsafe_allow_html=True)
        for o in dna["swot"]["opportunities"]:
            st.write(f"🌟 {o}")
            
    with swot2:
        st.markdown("<div class='swot-header' style='background: linear-gradient(90deg, #b71c1c, #d32f2f);'>DEBILIDADES</div>", unsafe_allow_html=True)
        for w in dna["swot"]["weaknesses"]:
            st.write(f"⚠️ {w}")
            
        st.markdown("<div class='swot-header' style='background: linear-gradient(90deg, #4a148c, #6a1b9a);'>AMENAZAS</div>", unsafe_allow_html=True)
        for t in dna["swot"]["threats"]:
            st.write(f"⚡ {t}")

    st.markdown("---")
    st.subheader("Ruta Crítica de Desarrollo Profesional")
    for path in dna["career_path"]:
        st.markdown(f"""
        <div class='timeline-phase'>
            <h4>{path['phase']}</h4>
            <p><strong>Foco:</strong> {path['focus']}</p>
            <p><strong>Cargos Meta:</strong> {', '.join(path['target_roles'])}</p>
        </div>
        """, unsafe_allow_html=True)

# ==================== TAB 2: CV ATS ANALYZER ====================
with tabs[1]:
    st.header("Auditoría de CV & Escáner ATS")
    st.write("Auditoría en tiempo real de `data/cv_original.pdf` contra motores ATS.")
    
    analysis = agents["analyzer"].analyze()
    score = analysis["overall_employability_score"]
    
    score_col, metrics_col = st.columns([1, 2])
    with score_col:
        st.markdown("<div class='metric-card' style='text-align:center;'>", unsafe_allow_html=True)
        st.subheader("Puntaje Global")
        st.write(f"<h1 style='font-size:4.5rem; color:#00d2ff; margin:0;'>{score}%</h1>", unsafe_allow_html=True)
        st.progress(score / 100)
        st.write("Calificación ATS ponderada")
        st.markdown("</div>", unsafe_allow_html=True)
        
    with metrics_col:
        st.subheader("Calificaciones por Especialidad Profesional")
        score_grid1, score_grid2, score_grid3 = st.columns(3)
        with score_grid1:
            st.metric("ATS Score", f"{analysis['scores']['ATS Score']}/100")
            st.metric("SST Score", f"{analysis['scores']['SST Score']}/100")
        with score_grid2:
            st.metric("Recruiter Score", f"{analysis['scores']['Recruiter Score']}/100")
            st.metric("HR Score", f"{analysis['scores']['HR Score']}/100")
        with score_grid3:
            st.metric("Analytics Score", f"{analysis['scores']['Analytics Score']}/100")
            st.metric("Executive Score", f"{analysis['scores']['Executive Score']}/100")
            
    st.markdown("---")
    
    err_col, skill_col = st.columns(2)
    with err_col:
        st.subheader("Inconsistencias y Errores Ortográficos a Corregir")
        for err in analysis["findings"]["errors_and_omissions"]:
            severity_icon = "🔴" if err["severity"] == "Alta" else "🟡"
            st.warning(f"**{severity_icon} {err['finding']}** (Impacto: {err['severity']})\n\n👉 *Acción sugerida:* {err['recommendation']}")
            
        for warn in analysis["findings"]["structure_warnings"]:
            st.error(f"❌ **{warn['type']}**: {warn['message']} (Impacto: {warn['impact']})")
            
    with skill_col:
        st.subheader("Competencias Ocultas Detectadas")
        st.info("Habilidades técnicas e intangibles identificadas por los agentes, listas para ser proyectadas en entrevistas:")
        for hs in analysis["findings"]["hidden_skills"]:
            st.markdown(f"""
            - **{hs['skill']}**  
              *Pistas en CV:* "{hs['clue']}"  
              *Sugerencia estratégica:* {hs['recommendation']}
            """)

# ==================== TAB 3: CV ATS OPTIMIZER ====================
with tabs[2]:
    st.header("Optimizador de CV por Proyectos (Metodología STAR)")
    st.write("Genera versiones de CV orientadas a logros de negocio cuantificables para diferentes tracks de reclutamiento.")
    
    track_select = st.selectbox(
        "Selecciona el perfil de optimización:",
        ["Safety & Health (SST)", "People Analytics / BI", "Executive / HR BP"],
        key="opt_select_tab3"
    )
    
    track_mapping = {
        "Safety & Health (SST)": "sst",
        "People Analytics / BI": "people_analytics",
        "Executive / HR BP": "executive"
    }
    
    target_track = track_mapping[track_select]
    opt_cv = agents["optimizer"].get_optimized_cv(target_track)
    
    st.subheader(f"Currículum Optimizado: {opt_cv['title']}")
    st.markdown(opt_cv["content"])
    
    st.download_button(
        label=f"Descargar CV Optimizado ({track_select})",
        data=opt_cv["content"],
        file_name=f"CV_Fabian_Cely_Optimized_{target_track}.md",
        mime="text/markdown",
        key="dl_btn_tab3"
    )

# ==================== TAB 4: LINKEDIN OPTIMIZER ====================
with tabs[3]:
    st.header("Auditoría de SEO & Perfil de LinkedIn")
    li_rec = agents["linkedin"].get_recommendations()
    
    st.subheader("Titulares Sugeridos (Headline)")
    for i, headline in enumerate(li_rec["headlines"]):
        st.success(f"**Opción {i+1}:**  \n`{headline}`")
        
    st.subheader("Sección 'Acerca de' (About) Copywriting")
    st.text_area("Copiar descripción del perfil:", value=li_rec["about"], height=250, key="about_tab4")
    
    st.subheader("Optimización de Trayectoria Experiencia")
    for exp in li_rec["experience"]:
        st.markdown(f"#### {exp['role']}")
        col_b, col_a = st.columns(2)
        with col_b:
            st.warning(f"**Antes (CV Original):**  \n{exp['before']}")
        with col_a:
            st.info(f"**Después (LinkedIn Optimizado):**  \n{exp['after']}")
            
    st.subheader("Listado de Palabras Clave para Búsqueda (Keywords)")
    st.write(", ".join([f"`{kw}`" for kw in li_rec["seo_keywords"]]))
    
    st.subheader("Diseño de Banner de Portada")
    st.info(li_rec["banner"])

# ==================== TAB 5: BUSCADOR DE EMPLEOS (RE-DESIGNED) ====================
with tabs[4]:
    st.header("Buscador de Empleo Inteligente y Aplicación Web Directa")
    st.write("Explora y filtra vacantes compatibles. Puedes ir directamente al portal web original para aplicar o postularte en Autopiloto.")
    
    # Run scraper trigger button
    trigger_col1, trigger_col2 = st.columns([2, 1])
    with trigger_col1:
        st.info("🔍 Modifica los filtros del panel lateral (Sidebar) para refinar tu búsqueda en tiempo real por salario, modalidad, palabras clave y tracks.")
    with trigger_col2:
        run_scan_btn = st.button("🔄 Sincronizar / Escanear Vacantes", use_container_width=True)
        if run_scan_btn:
            with st.spinner("Conectando con LinkedIn, Computrabajo, GetOnBoard..."):
                sc_res = agents["scraper"].run_scraper()
                st.success(f"Escaneo exitoso. Encontradas {sc_res['found_count']} vacantes.")
                
    st.markdown("---")
    
    # Load all jobs and filter them based on Sidebar widgets
    jobs_path = "data/jobs_found.json"
    if os.path.exists(jobs_path):
        with open(jobs_path, "r", encoding="utf-8") as f:
            all_jobs = json.load(f)
            
        # Filtering logic
        filtered_list = []
        for job in all_jobs:
            # 1. Salary check
            sal = job.get("salary", 0)
            if not (min_sal <= sal <= max_sal):
                continue
                
            # 2. Modality check
            modal = job.get("modality", "")
            if modal == "Remoto" and "Remoto" not in selected_modalities:
                continue
            if modal == "Híbrido" and "Híbrido" not in selected_modalities:
                continue
            if modal == "Presencial" and "Presencial" not in selected_modalities:
                continue
                
            # 3. Search query check
            if search_query:
                q = search_query.lower()
                text_content = (job["title"] + " " + job["company"] + " " + job["description"] + " " + " ".join(job["requirements"]["skills"])).lower()
                if q not in text_content:
                    continue
                    
            # Calculate compatibility
            match_res = agents["matching"].calculate_match(job)
            
            # 4. Track check (based on classification)
            title_lower = job["title"].lower()
            desc_lower = job["description"].lower()
            
            is_sst = any(k in title_lower or k in desc_lower for k in ["sst", "seguridad", "salud", "hse"])
            is_analytics = any(k in title_lower or k in desc_lower for k in ["analytics", "bi", "data", "report", "power bi"])
            is_executive = any(k in title_lower for k in ["jefe", "gerente", "director", "coordinador"])
            is_hr = not (is_sst or is_analytics) or "recursos" in title_lower or "humanos" in title_lower or "talent" in title_lower
            
            tracks_of_job = []
            if is_sst: tracks_of_job.append("SST")
            if is_analytics: tracks_of_job.append("People Analytics / BI")
            if is_hr: tracks_of_job.append("HR BP")
            if is_executive: tracks_of_job.append("Executive")
            
            # Check if any track of job matches selected tracks
            if not any(t in selected_tracks for t in tracks_of_job):
                continue
                
            filtered_list.append({
                "job": job,
                "score": match_res["score"],
                "tier": match_res["tier"],
                "details": match_res
            })
            
        # Sort by score descending
        filtered_list.sort(key=lambda x: x["score"], reverse=True)
        
        if not filtered_list:
            st.warning("No se encontraron ofertas de empleo que coincidan con los filtros seleccionados.")
        else:
            col_list, col_visual = st.columns([3, 2])
            
            with col_list:
                st.subheader(f"Resultados de Búsqueda ({len(filtered_list)} ofertas)")
                for item in filtered_list:
                    j = item["job"]
                    score = item["score"]
                    tier = item["tier"]
                    
                    # Set badge color
                    badge_color = "#2a9d8f" # green
                    if score < 60: badge_color = "#e63946" # red
                    elif score < 70: badge_color = "#6b7280" # grey
                    elif score < 80: badge_color = "#f4a261" # orange
                    elif score < 90: badge_color = "#457b9d" # blue
                    
                    st.markdown(f"""
                    <div class="job-card">
                        <div style="display:flex; justify-content:space-between; align-items:center;">
                            <h4 style="margin:0; color:#ffffff;">{j['title']}</h4>
                            <span class="match-badge" style="background-color:{badge_color}; color:white;">{tier} ({score}%)</span>
                        </div>
                        <p style="margin:4px 0; color:#00d2ff; font-weight:600;">{j['company']}</p>
                        <p style="margin:4px 0; font-size:0.9rem; color:#8892b0;">📍 {j['location']} | 💼 {j['modality']} | 💰 ${j['salary']:,.0f} COP</p>
                        <p style="font-size:0.9rem; margin-top:8px; line-height:1.4;">{j['description'][:200]}...</p>
                    </div>
                    """, unsafe_allow_html=True)
                    
                    # Dynamic detail section inside expander
                    with st.expander(f"⚙️ Detalles de Aplicación - {j['title']} en {j['company']}"):
                        # Direct Apply Link (Visual enhancement requested by user)
                        app_url = j.get("application_url", "https://www.linkedin.com")
                        
                        btn_col1, btn_col2 = st.columns(2)
                        with btn_col1:
                            st.link_button("🔗 Ir a la Web y Aplicar Directo", url=app_url, use_container_width=True)
                        with btn_col2:
                            # Autopilot local button
                            auto_apply_btn = st.button("🚀 Registrar Aplicación Autopiloto", key=f"auto_{j['id']}", use_container_width=True)
                            
                        if auto_apply_btn:
                            with st.spinner("Adaptando currículum y carta..."):
                                # Determine best track
                                best_track = "sst" if is_sst else ("people_analytics" if is_analytics else "executive")
                                app_res = agents["applications"].apply_to_job(j["id"], best_track)
                                if app_res["status"] == "success":
                                    st.success(f"¡Postulación Autopiloto Registrada! CV en `{app_res['custom_cv_path']}` y carta en `{app_res['cover_letter_path']}`.")
                                    
            with col_visual:
                st.subheader("Visualización de Compatibilidad")
                if filtered_list:
                    # Select first job as default display in charts, or let user select
                    selected_title = st.selectbox(
                        "Selecciona una oferta para graficar:",
                        [f"{x['job']['title']} ({x['job']['company']})" for x in filtered_list]
                    )
                    
                    # Find selected job
                    selected_job_item = next(x for x in filtered_list if f"{x['job']['title']} ({x['job']['company']})" == selected_title)
                    job_obj = selected_job_item["job"]
                    job_details = selected_job_item["details"]
                    job_score = selected_job_item["score"]
                    job_tier = selected_job_item["tier"]
                    
                    # Display gauge chart
                    st.plotly_chart(make_gauge_chart(job_score, f"Match: {job_obj['title']}"), use_container_width=True)
                    
                    st.write("**Desglose de Compatibilidad:**")
                    col_bar1, col_bar2 = st.columns(2)
                    with col_bar1:
                        st.write(f"🛠️ Habilidades: **{job_details['breakdown']['skills_score']}%**")
                        st.progress(job_details['breakdown']['skills_score'] / 100)
                        
                        st.write(f"📈 Experiencia: **{job_details['breakdown']['experience_score']}%**")
                        st.progress(job_details['breakdown']['experience_score'] / 100)
                        
                        st.write(f"🎓 Educación: **{job_details['breakdown']['education_score']}%**")
                        st.progress(job_details['breakdown']['education_score'] / 100)
                    with col_bar2:
                        st.write(f"💵 Salario: **{job_details['breakdown']['salary_score']}%**")
                        st.progress(job_details['breakdown']['salary_score'] / 100)
                        
                        st.write(f"💻 Modalidad: **{job_details['breakdown']['modality_score']}%**")
                        st.progress(job_details['breakdown']['modality_score'] / 100)
                        
                        st.write(f"🗣️ Idioma: **{job_details['breakdown']['language_score']}%**")
                        st.progress(job_details['breakdown']['language_score'] / 100)

# ==================== TAB 6: SEGUIMIENTO DE POSTULACIONES ====================
with tabs[5]:
    st.header("Historial de Postulaciones y Cartas de Presentación")
    apps_list = agents["applications"].get_applications()
    
    if not apps_list:
        st.info("No tienes postulaciones registradas en tu historial.")
    else:
        for app in apps_list:
            with st.container():
                st.markdown(f"""
                <div class="metric-card">
                    <h4>{app['title']} - <span style="color:#00d2ff;">{app['company']}</span></h4>
                    <p>📅 Aplicado el: {app['applied_date']} | Status: <code>{app['status']}</code></p>
                    <p>📂 CV: <code>{app['custom_cv_path']}</code> | Carta: <code>{app['cover_letter_path']}</code></p>
                    <p>📝 Notas: {app['notes']}</p>
                </div>
                """, unsafe_allow_html=True)
                
                # Expand to view documents
                with st.expander(f"Ver Documentos Generados para {app['company']}", expanded=False):
                    doc_col1, doc_col2 = st.columns(2)
                    with doc_col1:
                        st.subheader("CV Personalizado")
                        if os.path.exists(app['custom_cv_path']):
                            with open(app['custom_cv_path'], "r", encoding="utf-8") as f:
                                st.markdown(f.read()[:850] + "\n\n... (Trunco) ...")
                        else:
                            st.write("CV adaptado no encontrado localmente.")
                    with doc_col2:
                        st.subheader("Carta de Presentación")
                        if os.path.exists(app['cover_letter_path']):
                            with open(app['cover_letter_path'], "r", encoding="utf-8") as f:
                                st.markdown(f.read())
                        else:
                            st.write("Carta no encontrada localmente.")
                            
                    # Update status
                    new_status = st.selectbox(
                        "Actualizar estado:",
                        ["Enviado", "En Proceso", "Entrevista", "Rechazado", "Oferta Recibida"],
                        key=f"st_sel_{app['application_id']}"
                    )
                    status_note = st.text_input("Añadir nota adicional:", "", key=f"st_note_{app['application_id']}")
                    up_btn = st.button("Guardar Cambios", key=f"st_btn_{app['application_id']}")
                    if up_btn:
                        up_res = agents["applications"].update_status(app['application_id'], new_status, status_note)
                        if up_res["status"] == "success":
                            st.success("Estado actualizado. Refresca la aplicación.")

# ==================== TAB 7: SIMULADOR DE ENTREVISTAS ====================
with tabs[6]:
    st.header("Simulador de Entrevistas & Feedback STAR")
    int_track = st.selectbox(
        "Seleccione el track de simulación:",
        ["Seguridad y Salud en el Trabajo (SST)", "People Analytics / Análisis de Datos", "Liderazgo y Recursos Humanos (HRBP)"],
        key="int_select_tab7"
    )
    
    track_code = "sst"
    if "Analytics" in int_track:
        track_code = "analytics"
    elif "Liderazgo" in int_track:
        track_code = "hr"
        
    questions = agents["interview"].get_questions_for_track(track_code)
    
    for i, q in enumerate(questions):
        st.markdown(f"""
        <div class="metric-card">
            <h5>Pregunta {i+1}: {q['question']}</h5>
            <p style="color:#8892b0; font-size:0.9rem;">🎯 Intención: {q['intent']}</p>
        </div>
        """, unsafe_allow_html=True)
        
        user_ans = st.text_area("Tu respuesta:", key=f"ans_input_{q['id']}", height=120)
        eval_btn = st.button("Evaluar Respuesta", key=f"eval_btn_input_{q['id']}")
        
        if eval_btn:
            if not user_ans:
                st.error("Por favor ingresa una respuesta.")
            else:
                eval_res = agents["interview"].evaluate_answer(q["id"], user_ans)
                st.subheader("Evaluación del Simulador:")
                st.metric("Calificación", f"{eval_res['score']}/100")
                if eval_res["score"] >= 90:
                    st.success(eval_res["feedback"])
                elif eval_res["score"] >= 70:
                    st.warning(eval_res["feedback"])
                else:
                    st.error(eval_res["feedback"])
                    
                st.checkbox("¿Situación definida?", value=eval_res["star_checklist"]["situation_explained"], disabled=True, key=f"chk_s_{q['id']}")
                st.checkbox("¿Acciones detalladas?", value=eval_res["star_checklist"]["action_detailed"], disabled=True, key=f"chk_a_{q['id']}")
                st.checkbox("¿Resultados cuantificados?", value=eval_res["star_checklist"]["result_quantified"], disabled=True, key=f"chk_r_{q['id']}")
                
                st.info(f"💡 Guía de mejora: {q['star_guideline']}")

# ==================== TAB 8: COACHING & CRECIMIENTO ====================
with tabs[7]:
    st.header("Análisis de Brechas (Gap Analysis) y Plan de Formación")
    
    coach_advice = agents["coach"].get_coach_advice()
    st.subheader("Posicionamiento de Marca Personal")
    st.info(coach_advice["strategic_summary"])
    
    st.subheader("Acciones Tácticas del Mentor")
    for r in coach_advice["pillars_recommendations"]:
        prio_icon = "🔴" if r["priority"] == "Crítica" else "🟡"
        st.markdown(f"**{prio_icon} {r['pillar']}** (Prioridad: {r['priority']})")
        st.write(r["action"])
        st.write("")
        
    st.markdown("---")
    
    st.subheader("Gaps por Líneas de Carrera")
    gaps = agents["gap"].analyze_gaps()
    
    col_gap1, col_gap2, col_gap3 = st.columns(3)
    with col_gap1:
        st.markdown("<div class='metric-card'>", unsafe_allow_html=True)
        st.write(f"#### {gaps['sst']['track_label']}")
        st.write(f"**Estado:** {gaps['sst']['overall_gap_status']}")
        if gaps["sst"]["missing_foundational"]:
            st.write(f"❌ *Pendiente:* {', '.join(gaps['sst']['missing_foundational'])}")
        st.write("**Avanzados:**")
        for item in gaps["sst"]["missing_advanced"]:
            st.write(f"- {item}")
        st.markdown("</div>", unsafe_allow_html=True)
        
    with col_gap2:
        st.markdown("<div class='metric-card'>", unsafe_allow_html=True)
        st.write(f"#### {gaps['people_analytics']['track_label']}")
        st.write(f"**Estado:** {gaps['people_analytics']['overall_gap_status']}")
        if gaps["people_analytics"]["missing_foundational"]:
            st.write(f"❌ *Pendiente:* {', '.join(gaps['people_analytics']['missing_foundational'])}")
        st.write("**Avanzados:**")
        for item in gaps["people_analytics"]["missing_advanced"]:
            st.write(f"- {item}")
        st.markdown("</div>", unsafe_allow_html=True)
        
    with col_gap3:
        st.markdown("<div class='metric-card'>", unsafe_allow_html=True)
        st.write(f"#### {gaps['hr_leader']['track_label']}")
        st.write(f"**Estado:** {gaps['hr_leader']['overall_gap_status']}")
        if gaps["hr_leader"]["missing_foundational"]:
            st.write(f"❌ *Pendiente:* {', '.join(gaps['hr_leader']['missing_foundational'])}")
        st.write("**Avanzados:**")
        for item in gaps["hr_leader"]["missing_advanced"]:
            st.write(f"- {item}")
        st.markdown("</div>", unsafe_allow_html=True)
        
    st.markdown("---")
    
    st.subheader("Cursos de Formación Recomendados")
    courses = agents["learning"].get_course_recommendations()
    
    df_courses = pd.DataFrame([
        {
            "Curso/Tema": c["topic"],
            "Plataformas": ", ".join(c["recommended_platforms"]),
            "Duración": c["duration"],
            "Prioridad": c["priority"],
            "Objetivo": c["reason"]
        }
        for c in courses
    ])
    st.table(df_courses)
    
    st.subheader("Consejos de Mentalidad de Carrera")
    for tip in coach_advice["career_mindset_tips"]:
        st.markdown(f"💡 {tip}")
