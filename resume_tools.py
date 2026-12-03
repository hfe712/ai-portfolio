"""Facts about Hunter Evans, plus the functions the AI can call to look them up.

The AI never sees this file directly. It only sees each function's name,
parameters and docstring, then asks our code to run one when it needs a fact.
"""

PROFILE = {
    "name": "Hunter Evans",
    "title": "Full Stack Software Engineer",
    "location": "Huntsville, AL",
    "years_experience": "4+",
    "summary": (
        "Full Stack Software Engineer with 4+ years of experience building and "
        "maintaining web applications with PHP, MySQL, JavaScript, HTML, and CSS. "
        "Skilled in API development, third-party API integration, and building "
        "customer-facing products, with a strong track record of debugging "
        "production issues to their root cause and turning customer requirements "
        "into working features."
    ),
}

CONTACT = {
    "email": "hfe712@gmail.com",
    "phone": "(205) 510-8245",
    "location": "Huntsville, AL",
    "github": "https://github.com/hfe712",
}

EXPERIENCE = [
    {
        "company": "CaseSmart",
        "title": "Senior Full Stack Software Engineer",
        "start": "November 2024",
        "end": "November 2026",
        "highlights": [
            "Built a customer-facing scheduling and calendaring product from the ground up, "
            "supporting multiple job and report types, and delivered it within a single quarter.",
            "Designed and developed 4 APIs for the CaseSmart platform and integrated 6 third-party "
            "APIs, including telephony services, to connect the platform with external systems.",
            "Developed and maintained features across the full stack, from MySQL database schema "
            "and PHP server-side logic to JavaScript, HTML, and CSS front-end interfaces.",
            "Diagnosed and resolved production issues, tracing customer reports back to their root "
            "cause in code and data and delivering reliable fixes.",
        ],
    },
    {
        "company": "RepAgencyWorks & FJ Evans Engineering",
        "title": "Software Engineer",
        "start": "August 2022",
        "end": "November 2024",
        "highlights": [
            "Maintained and extended RepAgencyWorks.com, the primary platform court reporting "
            "agencies use to manage jobs, calendars, firms, reports, transcripts, and invoices.",
            "Resolved hundreds of tickets, roughly half bug fixes and half new features.",
            "Added the ability to create Zoom meetings directly from the platform.",
            "Enhanced fjevans.com, a business management tool for sales representatives, to make it "
            "more marketable to new clients. Features include purchase orders, inventory, client "
            "records, finances, reporting, and invoicing.",
        ],
    },
]

EDUCATION = [
    {
        "school": "Auburn University",
        "degree": "Bachelor of Software Engineering",
        "graduated": "Spring 2022",
    },
]

SKILLS = {
    "languages_and_web": ["PHP", "JavaScript", "MySQL", "SQL", "HTML", "CSS", "AJAX", "Python"],
    "apis_and_integrations": [
        "API design and development",
        "Third-party API integration (including telephony)",
        "Third-party website integrations",
    ],
    "engineering": [
        "Full stack web development",
        "Debugging and root cause analysis",
        "Production support",
        "Database management",
    ],
    "customer_support": [
        "Diagnosing customer-reported issues",
        "Translating customer requests into features",
        "Direct client communication",
    ],
}


# ---------- Functions the AI can call ----------

def get_profile_summary() -> dict:
    """Get Hunter's name, job title, location, years of experience, and professional summary."""
    return PROFILE


def get_contact_info() -> dict:
    """Get how to contact Hunter: email address, location, and GitHub profile."""
    return CONTACT


def get_work_experience(company: str) -> dict:
    """Get Hunter's work history: companies, job titles, dates, and accomplishments.

    Args:
        company: Part of a company name to filter by (for example "CaseSmart"),
            or "all" to get every job.
    """
    if company.strip().lower() == "all":
        return {"jobs": EXPERIENCE}
    matches = [job for job in EXPERIENCE if company.lower() in job["company"].lower()]
    if not matches:
        return {
            "jobs": [],
            "note": f"No job found matching '{company}'.",
            "known_companies": [job["company"] for job in EXPERIENCE],
        }
    return {"jobs": matches}


def get_skills(category: str) -> dict:
    """Get Hunter's technical and professional skills.

    Args:
        category: One of "languages_and_web", "apis_and_integrations",
            "engineering", "customer_support", or "all" for every category.
    """
    if category.strip().lower() == "all":
        return SKILLS
    if category in SKILLS:
        return {category: SKILLS[category]}
    return {"error": f"Unknown category '{category}'.", "valid_categories": list(SKILLS)}


def get_education() -> dict:
    """Get Hunter's education: schools, degrees, and graduation dates."""
    return {"education": EDUCATION}


def search_experience(keyword: str) -> dict:
    """Search Hunter's job accomplishments and skills for a keyword or technology.

    Use this for questions like "Has Hunter worked with Zoom?" or "Does he know SQL?".

    Args:
        keyword: A single word or short phrase to search for, such as "Zoom" or "API".
    """
    word = keyword.lower()
    found = []
    for job in EXPERIENCE:
        for line in job["highlights"]:
            if word in line.lower():
                found.append({"company": job["company"], "detail": line})
    for category, items in SKILLS.items():
        for item in items:
            if word in item.lower():
                found.append({"skill_category": category, "detail": item})
    if not found:
        return {"matches": [], "note": f"Nothing found mentioning '{keyword}'."}
    return {"matches": found}


# The list Gemini is told about, and a lookup to run a call by name
TOOLS = [
    get_profile_summary,
    get_contact_info,
    get_work_experience,
    get_skills,
    get_education,
    search_experience,
]
TOOLS_BY_NAME = {func.__name__: func for func in TOOLS}