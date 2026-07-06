// CareerFit Agent - Client Side Interaction Script

// Sample presets mapping
const presets = {
    ml: {
        profile: `Professional Profile: Financial Control & Risk Specialist
Experience: 8 years in Financial Services.
Skills: Audit coordination, accounting controls, risk assessment, governance frameworks, stakeholder reporting.
Key Experience: Led operational validation checks for automated valuation tools; designed risk checks and governance protocols for digital reconciliation scripts.`,
        job: `Position: AI Governance & Operational Risk Manager (Asset Management)
Key Responsibilities:
- Design and execute operational risk frameworks for automated model workflows.
- Establish risk controls and audit oversight metrics for digital assets.
- Manage compliance stakeholder relationships and coordinate external audits.`
    },
    pm: {
        profile: `Professional Profile: Fund Operations & NAV Oversight Lead
Experience: 6 years in Investment Operations.
Skills: Custodian oversight, NAV validation, audit coordination, accounting controls, SLA monitoring, compliance.
Key Experience: Supervised third-party fund accounting services, managed custodian query lines, resolved accounting differences, and coordinated Year-End fund audits.`,
        job: `Position: Portfolio & Fund Oversight Specialist
Key Responsibilities:
- Oversee fund accounting operations, third-party administrators, and custodian banks.
- Review daily NAV calculations, verify valuation policies, and lead audit prep.
- Build accounting controls and draft portfolio risk summary reports.`
    },
    fe: {
        profile: `Professional Profile: Operations Transformation Associate
Experience: 5 years in Financial Operations.
Skills: Process optimization, control mapping, system migration, stakeholder coordination, audit readiness.
Key Experience: Coordinated audit readiness review during main ledger system migration; mapped internal control changes for digital tools.`,
        job: `Position: Financial Operations Transformation Consultant
Key Responsibilities:
- Partner with operations, risk, and compliance teams to design transformed operational flows.
- Map internal controls and ensure compliance for automated workflows.
- Guide change management and coordinate audit sign-offs.`
    }
};

document.addEventListener("DOMContentLoaded", () => {
    // DOM Elements
    const presetMlBtn = document.getElementById("preset-ml");
    const presetPmBtn = document.getElementById("preset-pm");
    const presetFeBtn = document.getElementById("preset-fe");
    const careerProfileText = document.getElementById("career-profile");
    const jobDescText = document.getElementById("job-description");
    const analyzeBtn = document.getElementById("analyze-btn");
    
    const agentSimSection = document.getElementById("agent-simulation");
    const resultsDashboard = document.getElementById("results-dashboard");
    
    const simulationProgress = document.getElementById("simulation-progress");
    const scoreCircle = document.getElementById("score-circle");
    const scoreValue = document.getElementById("score-value");
    const detectedRoleBadge = document.getElementById("detected-role");
    const detectedPositioningText = document.getElementById("detected-positioning");
    const nextStepText = document.getElementById("next-step-text");
    
    const strengthsList = document.getElementById("strengths-list");
    const gapsList = document.getElementById("gaps-list");
    const tailoringList = document.getElementById("tailoring-list");
    const questionsList = document.getElementById("questions-list");
    const scrollToTopBtn = document.getElementById("scroll-to-top-btn");

    // Load presets
    const loadPreset = (key) => {
        if (presets[key]) {
            careerProfileText.value = presets[key].profile;
            jobDescText.value = presets[key].job;
            
            // Highlight action button to guide user
            analyzeBtn.classList.add("pulse-highlight");
            setTimeout(() => analyzeBtn.classList.remove("pulse-highlight"), 1500);
        }
    };

    presetMlBtn.addEventListener("click", () => loadPreset("ml"));
    presetPmBtn.addEventListener("click", () => loadPreset("pm"));
    presetFeBtn.addEventListener("click", () => loadPreset("fe"));

    // Scroll back to top
    scrollToTopBtn.addEventListener("click", () => {
        window.scrollTo({
            top: careerProfileText.offsetTop - 50,
            behavior: "smooth"
        });
    });

    // Run agent fit analysis
    analyzeBtn.addEventListener("click", async () => {
        const profile = careerProfileText.value.trim();
        const jobDesc = jobDescText.value.trim();

        if (!profile || !jobDesc) {
            alert("Please fill in both the Career Profile and Job Description fields.");
            return;
        }

        // Initialize UI State
        resultsDashboard.classList.add("hidden");
        agentSimSection.classList.remove("hidden");
        analyzeBtn.disabled = true;
        analyzeBtn.style.opacity = "0.7";

        // Scroll to simulation status panel
        window.scrollTo({
            top: agentSimSection.offsetTop - 30,
            behavior: "smooth"
        });

        // Backend Request (initiated concurrently with simulation)
        let responseData = null;
        let responseError = null;
        
        const fetchPromise = fetch("/analyze", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                career_profile: profile,
                job_description: jobDesc
            })
        }).then(res => {
            if (!res.ok) throw new Error("Server analysis failed");
            return res.json();
        }).then(data => {
            responseData = data;
        }).catch(err => {
            responseError = err.message;
        });

        // Steps sequence for multi-agent simulation
        const agentSteps = [
            { id: "agent-profile", startMsg: "Analysing career profile details...", endMsg: "Career profile analysed." },
            { id: "agent-analyst", startMsg: "Extracting key job qualifications...", endMsg: "Requirements identified." },
            { id: "agent-fit", startMsg: "Mapping fit scores and mapping overlaps...", endMsg: "Alignment scored." },
            { id: "agent-cv", startMsg: "Drafting concrete CV modifications...", endMsg: "Tailoring strategies completed." },
            { id: "agent-clarification", startMsg: "Auditing missing items and questions...", endMsg: "Analysis completed." }
        ];

        // Animate simulation steps sequentially
        for (let i = 0; i < agentSteps.length; i++) {
            const step = agentSteps[i];
            const element = document.getElementById(step.id);
            const statusTextEl = element.querySelector(".agent-status");

            // Mark active
            element.classList.add("active");
            statusTextEl.textContent = step.startMsg;
            simulationProgress.style.width = `${(i + 1) * 20}%`;
            
            // Wait to simulate work
            await new Promise(resolve => setTimeout(resolve, 800));

            // Mark complete
            element.classList.remove("active");
            element.classList.add("completed");
            statusTextEl.textContent = step.endMsg;
        }

        // Wait for the backend response to finish if it hasn't already
        await fetchPromise;

        // Reset analysis button state
        analyzeBtn.disabled = false;
        analyzeBtn.style.opacity = "1";

        if (responseError) {
            alert(`Error during analysis: ${responseError}`);
            agentSimSection.classList.add("hidden");
            return;
        }

        // Render Dashboard Results
        if (responseData) {
            renderDashboard(responseData);
        }
    });

    const renderDashboard = (data) => {
        // Hide loader, show dashboard
        agentSimSection.classList.add("hidden");
        resultsDashboard.classList.remove("hidden");

        // Clear previous lists
        strengthsList.innerHTML = "";
        gapsList.innerHTML = "";
        tailoringList.innerHTML = "";
        questionsList.innerHTML = "";

        // Fill static fields
        detectedRoleBadge.textContent = data.role_type;
        detectedPositioningText.textContent = data.candidate_positioning;
        nextStepText.textContent = data.recommended_next_step;

        // Populate lists
        data.matching_strengths.forEach(item => {
            const li = document.createElement("li");
            li.textContent = item;
            strengthsList.appendChild(li);
        });

        data.gaps_or_risks.forEach(item => {
            const li = document.createElement("li");
            li.textContent = item;
            gapsList.appendChild(li);
        });

        data.cv_tailoring_suggestions.forEach(item => {
            const li = document.createElement("li");
            li.textContent = item;
            tailoringList.appendChild(li);
        });

        data.clarifying_questions.forEach(item => {
            const li = document.createElement("li");
            li.textContent = item;
            questionsList.appendChild(li);
        });

        // Scroll to dashboard
        window.scrollTo({
            top: resultsDashboard.offsetTop - 30,
            behavior: "smooth"
        });

        // Animate circular SVG gauge and numbers
        const score = data.match_score;
        const circumference = 2 * Math.PI * 50; // r=50 -> 314.159
        
        // Reset gauge first
        scoreCircle.style.strokeDashoffset = circumference;
        
        // Trigger repaint to enable transition animation
        setTimeout(() => {
            const offset = circumference - (circumference * score / 100);
            scoreCircle.style.strokeDashoffset = offset;
            
            // Adjust score circle color depending on fit level
            if (score >= 80) {
                scoreCircle.style.stroke = "var(--accent-teal)";
            } else if (score >= 60) {
                scoreCircle.style.stroke = "var(--accent-amber)";
            } else {
                scoreCircle.style.stroke = "var(--accent-coral)";
            }
        }, 100);

        // Animate text counter
        let count = 0;
        const speed = 20; // smaller is faster
        const counter = setInterval(() => {
            if (count >= score) {
                scoreValue.textContent = score;
                clearInterval(counter);
            } else {
                count++;
                scoreValue.textContent = count;
            }
        }, speed);
    };
});
