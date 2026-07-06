import os
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# Simulated multi-agent analysis logic
def run_multi_agent_fit_analysis(profile, job_desc):
    """
    Simulates a multi-step agent workflow:
    1. Profile Agent: parses profile keywords and background.
    2. Job Analyst Agent: extracts requirements from the job description.
    3. Fit Scoring Agent: computes match score.
    4. CV Coach Agent: devises tailoring recommendations.
    5. Clarification Agent: notes missing details.
    """
    p_lower = profile.lower()
    j_lower = job_desc.lower()
    
    # Financial services operations and risk-specific classification
    if "ai" in p_lower and ("governance" in p_lower or "risk" in p_lower or "policy" in p_lower):
        role_type = "AI Risk / AI Governance"
        candidate_positioning = "A seasoned financial controls professional stepping into AI risk governance, leveraging strong audit and compliance foundations to oversee automated systems."
        match_score = 85
        strengths = [
            "Solid financial services operations background combined with audit coordination experience.",
            "Practical exposure to validating AI automation workflows and defining governance controls.",
            "Clear capability in managing risk, compliance, and stakeholder alignment."
        ]
        gaps = [
            "No formal certification in emerging AI risk and audit frameworks (e.g., NIST AI RMF, ISO/IEC 42001).",
            "Resume currently lacks focus on the regulatory reporting aspects of automated models."
        ]
        suggestions = [
            "Frame your AI exposure as governance, control design, and model validation rather than software engineering.",
            "Add a dedicated section summarizing your experience coordinating audits for automated systems.",
            "Emphasize your stakeholder management role in aligning engineering deliverables with financial risk policies."
        ]
        questions = [
            "What frameworks (e.g., COSO, NIST, Basel) have you used to govern financial automation systems?",
            "Did you lead the regulatory compliance assessment for the AI automation projects you participated in?"
        ]
        next_step = "Align your CV to highlight risk control, audit coordination, and your experience establishing governance checklists for AI tools, then apply."
        
    elif "fund" in p_lower or "portfolio" in p_lower or "oversight" in p_lower or "custodian" in p_lower:
        role_type = "Fund Oversight / Portfolio Oversight"
        candidate_positioning = "An investment operations specialist with deep expertise in NAV validation, audit readiness, and custodian SLA monitoring."
        match_score = 90
        strengths = [
            "Deep experience in fund operations, NAV verification, and custodian oversight.",
            "Strong track record of coordinating internal and external audits for fund administration.",
            "Excellent understanding of accounting control design and operational flow charts."
        ]
        gaps = [
            "Limited discussion of specific regulatory policies (e.g., UCITS, AIFMD) governing the portfolio.",
            "Could highlight more details about managing SLA compliance with third-party administrators."
        ]
        suggestions = [
            "Highlight your direct responsibilities in supervising external fund administrators and managing custodian SLAs.",
            "Detail the scope and size (AUM) of the funds you have overseen in previous roles.",
            "Incorporate metrics showing reductions in audit cycle times or reconciliation errors."
        ]
        questions = [
            "What types of fund structures (e.g., mutual funds, hedge funds, private equity) have you overseen?",
            "How do you coordinate audit queries between custodians and external auditors?"
        ]
        next_step = "Emphasize SLA tracking, NAV verification controls, and audit coordination metrics in your CV, then submit."

    elif "transformation" in p_lower or "automation" in p_lower or "transition" in p_lower:
        role_type = "Operations Transformation"
        candidate_positioning = "A change-oriented financial operations associate experienced in control mapping, workflow automation, and system migrations."
        match_score = 78
        strengths = [
            "Strong foundation in financial operations risk, control design, and process optimization.",
            "Practical experience coordinating audit readiness and governance protocols during transitions.",
            "Proven stakeholder management skills across operations, compliance, and systems teams."
        ]
        gaps = [
            "Your profile does not explicitly list project management methodologies (e.g., Lean Six Sigma, Agile PM).",
            "Need to demonstrate more impact metrics for automation transformation projects."
        ]
        suggestions = [
            "Describe how you defined and verified operational control frameworks during process migrations.",
            "Quantify process improvements (e.g., 'reduced manual audit queries by 30% through control redesign').",
            "Add low-code automation tools (e.g., Alteryx, Power Automate) to your technical control toolkit."
        ]
        questions = [
            "What methodology do you follow when mapping and transforming manual financial workflows?",
            "How do you manage stakeholder resistance when introducing automation tools?"
        ]
        next_step = "Update your CV to highlight change management, operational control mapping, and transformation metrics, then apply."
        
    elif "policy" in p_lower or "regulation" in p_lower or "framework" in p_lower:
        role_type = "Financial Policy"
        candidate_positioning = "A compliance and regulatory policy advisor skilled in implementing policy compliance into operational accounting controls."
        match_score = 80
        strengths = [
            "Experienced in mapping financial policy changes to operational risk controls.",
            "Strong background in audit coordination and accounting control alignment.",
            "Excellent drafting skills for policy guidelines and internal governance standards."
        ]
        gaps = [
            "Limited description of cross-border or international financial regulations.",
            "Could show more exposure to digital asset policies or modern digital governance."
        ]
        suggestions = [
            "Highlight instances where you successfully implemented regulatory changes into day-to-day accounting controls.",
            "Detail your interactions with compliance committees and external regulatory bodies.",
            "Outline your experience drafting operational procedures and training materials."
        ]
        questions = [
            "Which regulatory bodies (e.g., SEC, FCA, ESMA) are most critical to your current operations?",
            "Have you updated policy manuals for automated systems or AI usage?"
        ]
        next_step = "Focus your resume bullet points on translating regulatory requirements into concrete operational procedures."

    elif "data" in p_lower or "enabled" in p_lower or "analytics" in p_lower:
        role_type = "Data-enabled Financial Operations"
        candidate_positioning = "A data-literate financial operations specialist utilizing reports, SQL, and Excel analytics to perform continuous audit testing."
        match_score = 83
        strengths = [
            "Strong ability to utilize data reporting tools for continuous auditing and control testing.",
            "Experienced in fund operations and resolving accounting control discrepancies.",
            "Comfortable bridging the gap between technical data outputs and financial business logic."
        ]
        gaps = [
            "Resume lacks references to automated audit tools or advanced data querying methods.",
            "Limited description of how data reconciliation issues are resolved systematically."
        ]
        suggestions = [
            "Explain how you use reporting tools (e.g., Excel macros, PowerBI, SQL queries) to verify financial records.",
            "Quantify the volume of records or data transactions checked under your oversight.",
            "Highlight audit readiness achievements showing how data-driven checks reduced reporting errors."
        ]
        questions = [
            "Which specific data tools are you comfortable using to extract or audit financial datasets?",
            "Have you worked with database teams to verify financial data lineage?"
        ]
        next_step = "Update your technical skills section to emphasize data reporting, ETL oversight, and continuous audit checks."

    else:
        # Default mock response for Risk & Control
        role_type = "Risk & Control"
        candidate_positioning = "A core risk and controls manager focused on SOX compliance, accounting controls, and stakeholder audit coordination."
        match_score = 88
        strengths = [
            "Extensive experience in accounting controls, risk assessment, and financial audit coordination.",
            "Solid stakeholder management across compliance, operations, and audit teams.",
            "Strong understanding of governance structures and control reporting."
        ]
        gaps = [
            "Profile could benefit from showing more data analysis skills for continuous auditing.",
            "Audit coordination is described generally; needs more focus on remediation planning."
        ]
        suggestions = [
            "Elaborate on how you designed, implemented, and tested key controls (e.g., SOX compliance).",
            "Highlight experience using data tools to perform control testing or automate risk reports.",
            "Include achievements detailing successful resolution of audit findings."
        ]
        questions = [
            "What software or tools do you use to document and monitor compliance risks?",
            "Have you designed control frameworks for automated financial pipelines?"
        ]
        next_step = "Highlight data-enabled testing methods, SOX compliance experience, and audit remediation leadership in your CV summary."

    # Guardrail filter: Treat technical skills (Python, SQL, AI, data tools) strictly as supporting tools
    # of the core financial operations, audit, control, risk, and governance identity.
    has_tech_skills = any(tech in p_lower for tech in ["python", "sql", "programming", "developer", "coding", "software engineer", "data scientist"])
    has_automation = any(auto in p_lower for auto in ["ai automation", "machine learning", "llm", "automation tool", "alteryx", "power automate"])

    if has_tech_skills:
        strengths.append("Possesses technical skills (e.g., Python, SQL, database queries) as strong supporting tools for operations auditing and data validation.")
        suggestions.append("CV Tailoring: Position your Python/SQL/data querying capabilities strictly as supporting tools for audit testing, control verification, and data lineage checks. Do NOT describe yourself as a programmer, coder, or technical developer.")
        gaps.append("Identity Risk: Potential for your resume to be parsed as a technical developer/engineer rather than a financial services control specialist.")

    if has_automation:
        strengths.append("Hands-on exposure to AI automation tools and digital models as a support asset to financial oversight.")
        suggestions.append("CV Tailoring: Frame your AI automation exposure around governance, model validation checks, and operational control verification rather than system creation.")
        gaps.append("Identity Risk: Potential for your career identity to tilt toward AI engineering rather than AI risk, compliance, and governance oversight.")

    return {
        "candidate_positioning": candidate_positioning,
        "role_type": role_type,
        "match_score": match_score,
        "matching_strengths": strengths,
        "gaps_or_risks": gaps,
        "cv_tailoring_suggestions": suggestions,
        "clarifying_questions": questions,
        "recommended_next_step": next_step
    }

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/analyze", methods=["POST"])
def analyze():
    data = request.get_json() or {}
    profile = data.get("career_profile", "")
    job_desc = data.get("job_description", "")
    
    if not profile.strip() or not job_desc.strip():
        return jsonify({"error": "Both career profile and job description are required."}), 400
        
    result = run_multi_agent_fit_analysis(profile, job_desc)
    return jsonify(result)

if __name__ == "__main__":
    app.run(debug=True, host="127.0.0.1", port=5000)
