# knowledge_base.py
# Structured knowledge base for the AI Chatbot
# Replace placeholder values with your actual institution's information

KNOWLEDGE_BASE = {

    "courses": {
        "default": (
            "We offer the following programs:\n\n"
            "• MBA (Master of Business Administration) — 2 years\n"
            "• BBA (Bachelor of Business Administration) — 3 years\n"
            "• B.Com (Bachelor of Commerce) — 3 years\n"
            "• BCA (Bachelor of Computer Applications) — 3 years\n"
            "• MCA (Master of Computer Applications) — 2 years\n"
            "• B.Tech in Computer Science — 4 years\n\n"
            "Would you like details about any specific program?"
        ),
        "keywords": {
            "mba": (
                "The MBA program is a 2-year postgraduate degree covering Finance, "
                "Marketing, HR, Operations, and Business Strategy. "
                "Eligibility: Any graduate with minimum 50% marks. "
                "Intake: 60 seats per batch."
            ),
            "bba": (
                "The BBA program is a 3-year undergraduate degree in Business Administration. "
                "It covers Management, Accounting, Economics, and Entrepreneurship. "
                "Eligibility: 10+2 pass with minimum 45% marks."
            ),
            "bca": (
                "The BCA program is a 3-year undergraduate degree in Computer Applications. "
                "It covers Programming, Web Development, Database Management, and Networking. "
                "Eligibility: 10+2 with Mathematics."
            ),
            "btech": (
                "The B.Tech in Computer Science is a 4-year undergraduate engineering degree. "
                "It covers Data Structures, Algorithms, AI/ML, Cloud Computing, and Software Engineering. "
                "Eligibility: 10+2 with Physics, Chemistry, and Mathematics."
            ),
            "mca": (
                "The MCA program is a 2-year postgraduate degree in Computer Applications. "
                "It covers Advanced Programming, AI, System Design, and Project Management. "
                "Eligibility: BCA or B.Sc Computer Science graduate."
            ),
        }
    },

    "fees": {
        "default": (
            "Fee structure for all programs:\n\n"
            "• MBA          — ₹1,20,000 per year\n"
            "• BBA          — ₹60,000 per year\n"
            "• B.Com        — ₹45,000 per year\n"
            "• BCA          — ₹55,000 per year\n"
            "• MCA          — ₹80,000 per year\n"
            "• B.Tech (CS)  — ₹90,000 per year\n\n"
            "Fees can be paid in two installments per semester. "
            "Scholarships are available for eligible students."
        ),
        "keywords": {
            "scholarship": (
                "We offer the following scholarships:\n\n"
                "• Merit Scholarship — Top 5% students get 50% fee waiver\n"
                "• Need-based Aid    — Up to 30% fee waiver based on family income\n"
                "• Sports Quota      — 25% waiver for state/national level athletes\n"
                "• SC/ST Scholarship — As per government norms\n\n"
                "Apply within 30 days of admission with supporting documents."
            ),
            "installment": (
                "Fees can be paid in two equal installments:\n"
                "• First installment — At the time of admission\n"
                "• Second installment — Beginning of second semester\n\n"
                "Accepted payment modes: Online transfer, DD, or Debit/Credit card."
            ),
            "hostel": (
                "Hostel fees are charged separately:\n\n"
                "• Single occupancy — ₹80,000 per year\n"
                "• Double occupancy — ₹55,000 per year\n\n"
                "Includes accommodation and meals."
            )
        }
    },

    "admissions": {
        "default": (
            "Admission Process:\n\n"
            "1. Fill the online application form at our website\n"
            "2. Upload required documents\n"
            "3. Pay the application fee of ₹500\n"
            "4. Appear for entrance test (if applicable)\n"
            "5. Attend counselling/interview\n"
            "6. Confirm admission by paying the first installment\n\n"
            "Applications are open from January to June every year."
        ),
        "keywords": {
            "document": (
                "Documents required for admission:\n\n"
                "• 10th marksheet and passing certificate\n"
                "• 12th marksheet and passing certificate\n"
                "• Graduation marksheets (for PG programs)\n"
                "• Transfer Certificate (TC) from previous institution\n"
                "• Character Certificate\n"
                "• Passport size photographs (4 copies)\n"
                "• Aadhar Card / Government ID proof\n"
                "• Caste certificate (if applicable)\n"
                "• Migration certificate (for students from other universities)"
            ),
            "eligibility": (
                "Eligibility criteria by program:\n\n"
                "• MBA    — Any graduate with 50% aggregate\n"
                "• BBA    — 10+2 with 45% aggregate\n"
                "• B.Com  — 10+2 with Commerce, 45% aggregate\n"
                "• BCA    — 10+2 with Mathematics\n"
                "• MCA    — BCA or B.Sc (CS) with 50% aggregate\n"
                "• B.Tech — 10+2 with PCM, 60% aggregate"
            ),
            "date": (
                "Important admission dates:\n\n"
                "• Application open   — 1st January\n"
                "• Application close  — 30th June\n"
                "• Entrance test      — 2nd week of July\n"
                "• Results            — Last week of July\n"
                "• Counselling        — 1st week of August\n"
                "• Classes begin      — 1st September"
            ),
            "entrance": (
                "Entrance test details:\n\n"
                "• MBA   — MAT / CAT score accepted, or institute entrance test\n"
                "• BBA   — Institute aptitude test (English, Math, Reasoning)\n"
                "• BCA   — Direct admission based on 12th marks\n"
                "• B.Tech — JEE Main score or institute test"
            )
        }
    },

    "placements": {
        "default": (
            "Placement Highlights:\n\n"
            "• Overall placement rate — 92%\n"
            "• Highest package        — ₹18 LPA\n"
            "• Average package        — ₹6.5 LPA\n"
            "• Companies visited      — 120+\n"
            "• Top recruiters         — TCS, Infosys, Wipro, Deloitte, HDFC Bank, "
            "Amazon, Accenture, Cognizant\n\n"
            "Our dedicated placement cell operates year-round to connect "
            "students with industry opportunities."
        ),
        "keywords": {
            "mba": (
                "MBA Placement Statistics:\n\n"
                "• Placement rate  — 95%\n"
                "• Average package — ₹8.2 LPA\n"
                "• Highest package — ₹18 LPA\n"
                "• Top sectors     — BFSI, Consulting, FMCG, IT\n"
                "• Top recruiters  — Deloitte, KPMG, ICICI Bank, HUL, Wipro"
            ),
            "internship": (
                "Internship Program:\n\n"
                "• All students undergo mandatory 2-month summer internship\n"
                "• Stipend range — ₹5,000 to ₹25,000 per month\n"
                "• Internship partners — 80+ companies\n"
                "• Many internships convert to full-time offers"
            ),
            "recruiter": (
                "Our top recruiting companies include:\n\n"
                "IT Sector      — TCS, Infosys, Wipro, HCL, Cognizant, Accenture\n"
                "BFSI           — HDFC Bank, ICICI Bank, Axis Bank, Bajaj Finance\n"
                "Consulting     — Deloitte, KPMG, EY\n"
                "E-commerce     — Amazon, Flipkart, Meesho\n"
                "Manufacturing  — Tata Motors, L&T, Bosch"
            )
        }
    },

    "recommendation": {
        "default": (
            "I can help you choose the right program! "
            "Please share your educational background and area of interest "
            "so I can give you a personalized recommendation."
        ),
        "profiles": {
            "commerce": {
                "interest_map": {
                    "business":  "Based on your commerce background, the MBA or BBA would be an excellent fit. MBA is ideal if you already have a degree and want to advance into management roles. BBA is perfect if you are looking for an undergraduate business degree.",
                    "accounts":  "With a commerce background and interest in accounts/finance, B.Com (Hons) or MBA with Finance specialization would suit you well. Both open doors in banking, audit, and financial services.",
                    "default":   "With a commerce background, you would thrive in BBA, B.Com, or MBA. These programs align perfectly with your existing knowledge of business and economics."
                }
            },
            "science": {
                "interest_map": {
                    "technology": "With a science background and interest in technology, BCA or B.Tech (CS) would be ideal. B.Tech offers deeper engineering knowledge while BCA focuses more on applications and software.",
                    "business":   "A science background combined with business interest is a great combination. Consider BBA with IT or MBA with Operations/Analytics after graduation.",
                    "default":    "With a science background, BCA, B.Tech, or MCA are strong choices depending on whether you prefer applied computing or engineering."
                }
            },
            "arts": {
                "interest_map": {
                    "business": "With an arts background, BBA is an excellent starting point. It covers management, communication, and business strategy — all areas where arts students naturally excel.",
                    "default":  "With an arts background, BBA or MBA are your best options. Your communication and analytical skills developed through arts will be a strong asset in business programs."
                }
            },
            "default": (
                "Here is a quick guide based on common profiles:\n\n"
                "• Commerce background → BBA, B.Com, MBA\n"
                "• Science background  → BCA, B.Tech, MCA\n"
                "• Arts background     → BBA, MBA\n"
                "• Working professional → MBA (best ROI)\n\n"
                "Tell me your specific background and interests for a tailored recommendation."
            )
        }
    },

    "fallback": (
        "I'm sorry, I didn't quite understand your query. "
        "I can help you with information about:\n\n"
        "• Courses and programs offered\n"
        "• Fee structure and scholarships\n"
        "• Admission process and eligibility\n"
        "• Placement statistics\n"
        "• Course recommendations based on your profile\n\n"
        "Please try rephrasing your question or choose one of the topics above."
    )
}


def get_response(intent, query, student_profile=None):
    """
    Fetch the most relevant response from the knowledge base.
    
    Args:
        intent         : Predicted intent string from the ML model
        query          : Original student query (lowercased)
        student_profile: Dict with keys 'qualification' and 'interest' (optional)
    
    Returns:
        response string
    """
    query = query.lower()

    if intent not in KNOWLEDGE_BASE:
        return KNOWLEDGE_BASE["fallback"]

    category = KNOWLEDGE_BASE[intent]

    # ── Recommendation intent: use student profile if available ────────────────
    if intent == "recommendation" and student_profile:
        qualification = student_profile.get("qualification", "").lower()
        interest      = student_profile.get("interest", "").lower()

        profile_data = None
        if "commerce" in qualification:
            profile_data = category["profiles"]["commerce"]
        elif "science" in qualification:
            profile_data = category["profiles"]["science"]
        elif "arts" in qualification:
            profile_data = category["profiles"]["arts"]

        if profile_data:
            interest_map = profile_data["interest_map"]
            for key in interest_map:
                if key != "default" and key in interest:
                    return interest_map[key]
            return interest_map["default"]

        return category["profiles"]["default"]

    # ── Keyword matching within the intent category ────────────────────────────
    if "keywords" in category:
        for keyword, response in category["keywords"].items():
            if keyword in query:
                return response

    # ── Fall back to the default response for that intent ─────────────────────
    return category["default"]