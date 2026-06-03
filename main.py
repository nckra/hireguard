suspicious_keywords = [
    "urgent payment",
    "send money",
    "no interview",
    "guaranteed salary",
    "work from home and earn instantly",
    "crypto payment",
    "registration fee",
    "pay first",
]

def analyze_job_posting(text):
    text_lower = text.lower()
    score = 0
    found_keywords = []

    for keyword in suspicious_keywords:
        if keyword in text_lower:
            score += 18
            found_keywords.append(keyword)

    if "gmail.com" in text_lower or "whatsapp" in text_lower or "telegram" in text_lower:
        score += 15
        found_keywords.append("informal contact channel")

    if "company website" in text_lower or "official email" in text_lower:
        score -= 10

    score = max(0, min(score, 100))

    if score >= 60:
        risk = "High"
    elif score >= 30:
        risk = "Medium"
    else:
        risk = "Low"

    return score, risk, found_keywords

if __name__ == "__main__":
    print("Fake Job Detector")
    print("=" * 35)
    posting = input("Paste job posting text: ")

    score, risk, found = analyze_job_posting(posting)

    print(f"Risk score: {score}/100")
    print(f"Risk level: {risk}")

    if found:
        print("\nDetected suspicious signals:")
        for item in found:
            print(f"- {item}")
    else:
        print("\nNo suspicious signals detected.")

    print("\nRecommendation:")
    if risk == "High":
        print("Avoid sharing personal information and verify the company independently.")
    elif risk == "Medium":
        print("Be careful and check the company website, email domain, and job details.")
    else:
        print("The job post looks relatively safe based on this rule-based analysis.")
