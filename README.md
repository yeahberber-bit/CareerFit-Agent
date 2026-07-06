# CareerFit Agent

CareerFit Agent is a beginner-friendly Python Flask application that simulates a **human-in-the-loop multi-agent AI workflow** to help professionals evaluate how well a job description fits their CV or career profile, identify gaps, and generate tailored CV improvement suggestions.

This project was built as a capstone prototype for the 5-Day AI Agents / Vibe Coding course.

---

## Problem Statement

Job seekers often struggle to decide whether a role is worth applying for and how to tailor their CV for that specific opportunity. This is especially difficult for professionals exploring a career transition across adjacent areas such as financial services operations, fund oversight, risk and control, AI governance, financial policy, or operations transformation.

A simple keyword match is not enough. A useful career assistant needs to understand the candidate's background, extract the role requirements, compare the two, identify risks or gaps, and ask clarifying questions when information is missing.

CareerFit Agent demonstrates how an agent-style workflow can support this decision-making process.

---

## What the App Does

The user pastes two inputs into the web application:

1. **CV or Career Profile**
2. **Job Description**

The app then generates a structured job fit report with:

* Candidate positioning
* Role type
* Match score
* Matching strengths
* Gaps or risks
* CV tailoring suggestions
* Clarifying questions
* Recommended next step

For this MVP, the job description is pasted manually instead of fetched from a URL.

---

## Why Agents?

This problem benefits from an agent workflow because it requires multiple reasoning steps rather than a single answer.

CareerFit Agent simulates a team of specialized agents:

1. 🔍 **Profile Agent**
   Analyzes the user's background, skills, experience level, and career direction.

2. 📋 **Job Analyst Agent**
   Extracts key requirements, seniority level, domain expectations, technical skills, and soft skills from the job description.

3. ⚖️ **Fit Scoring Agent**
   Compares the candidate profile with the job requirements and generates a match score.

4. ✍️ **CV Coach Agent**
   Suggests how the candidate could tailor their CV to better match the role.

5. ❓ **Clarification Agent**
   Asks follow-up questions when the agent needs more information, such as location preference, language ability, salary expectations, relocation flexibility, or depth of technical experience.

---

## Human-in-the-loop Design

The app is designed as a **human-in-the-loop career assistant**, not an automatic decision-maker.

When the profile or job description does not provide enough information, the Clarification Agent asks follow-up questions instead of making unsupported assumptions.

For example, it may ask:

* Are you willing to relocate for this role?
* Do you have direct experience with AI risk or model governance?
* Are you comfortable positioning yourself toward policy, risk, or operations transformation?
* Do you want the CV to sound more technical or more governance-focused?

This makes the workflow more realistic and safer for career decision-making.

---

## Role Classification Guardrail

The app includes a role-positioning guardrail.

If the user mentions tools such as Python, SQL, Alteryx, AI automation, or data analysis, the app treats them as supporting skills only. It should not automatically classify the user as a Data Scientist, Machine Learning Engineer, Python Developer, or Software Engineer unless the profile clearly supports that direction.

Instead, the app focuses on role types such as:

* Fund Oversight / Portfolio Oversight
* Risk & Control
* AI Risk / AI Governance
* Financial Policy
* Operations Transformation
* Data-enabled Financial Operations

---

## Tech Stack

* Python
* Flask
* HTML
* CSS
* JavaScript
* Simulated multi-agent logic using a mock backend response

No database is required for this MVP.

---

## Quick Start

Follow these instructions to run the application locally.

### 1. Set up the Environment

Open a terminal in the project directory:

```bash
python3 -m venv venv
source venv/bin/activate
```

### 2. Install Dependencies

```bash
pip install flask
```

### 3. Run the App

```bash
python app.py
```

Open your browser and go to:

```text
http://127.0.0.1:5000
```

---

## URL Scraping & Future Enhancements

For this MVP, users manually copy and paste the job description text.

URL-based job description fetching is a future enhancement. Many modern job boards use dynamic JavaScript rendering, authentication gates, login walls, and anti-scraping protection, which can make generic web scraping unreliable.

Manual copy-paste keeps the prototype simple, reliable, and beginner-friendly.

---

## How to Extend to a Live LLM

This prototype currently uses simulated agent logic. In a future version, it could be connected to a live LLM API such as Gemini API or OpenAI API.

### 1. Install Library

```bash
pip install google-genai
```

### 2. Configure Environment Variables

```bash
export GEMINI_API_KEY="your-api-key-here"
```

### 3. Example LLM Agent Function

```python
import os
import json
from google import genai
from google.genai import types

client = genai.Client()

def run_multi_agent_fit_analysis(profile, job_desc):
    prompt = f"""
    You are an expert career advisory system representing five agents:

    1. Profile Agent: understands the candidate's background.
    2. Job Analyst Agent: extracts job requirements.
    3. Fit Scoring Agent: compares fit and computes a score.
    4. CV Coach Agent: gives CV tailoring recommendations.
    5. Clarification Agent: asks questions when information is missing.

    Important role classification guardrail:
    If the user mentions Python, SQL, Alteryx, AI automation, or data tools, treat these as supporting skills only. Do not automatically classify the user as a Data Scientist, Machine Learning Engineer, Python Developer, or Software Engineer.

    Classify the target direction as exactly one of:
    - Fund Oversight / Portfolio Oversight
    - Risk & Control
    - AI Risk / AI Governance
    - Financial Policy
    - Operations Transformation
    - Data-enabled Financial Operations

    CAREER PROFILE:
    {profile}

    JOB DESCRIPTION:
    {job_desc}

    Return your output strictly as a JSON object with:
    - candidate_positioning
    - role_type
    - match_score
    - matching_strengths
    - gaps_or_risks
    - cv_tailoring_suggestions
    - clarifying_questions
    - recommended_next_step
    """

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
        config=types.GenerateContentConfig(
            response_mime_type="application/json"
        )
    )

    return json.loads(response.text)
```

---

## Limitations

This is a prototype and does not yet include:

* Live job board integration
* Automatic daily job updates
* PDF CV upload and parsing
* User login or saved history
* Database storage
* Real-time LLM API integration by default
* Automated job application submission

The current goal is to demonstrate the agent workflow and the human-in-the-loop design.

---

## Future Improvements

Future versions could include:

* Gemini API integration
* Job description URL parsing
* CV PDF upload
* Daily job feed refresh
* Saved candidate profile
* Saved job analysis history
* More detailed CV bullet rewriting
* Cover letter generation
* Role trend analysis across multiple job descriptions

---

## Summary

CareerFit Agent demonstrates how a simple Flask app can simulate an AI agent workflow for career decision support.

It helps users move from a raw CV and job description to a structured, explainable, and actionable job fit analysis.
