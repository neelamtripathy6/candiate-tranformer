from src.parser import read_resume, extract_email, extract_phone, extract_skills
import pandas as pd
import json

# Read CSV
df = pd.read_csv("input/recruiter.csv")
row = df.iloc[0]

# Candidate info
candidate = {
    "name": row["Name"],
    "email": row["Email"],
    "resume_path": "input/resume.pdf"
}

# Read resume text
resume_text = read_resume(candidate["resume_path"])

# Extract data
resume_email = extract_email(resume_text)
resume_phone = extract_phone(resume_text)
resume_skills = extract_skills(resume_text)

# Final structured output
output = {
    "candidate_details": {
        "name": candidate["name"],
        "email_csv": candidate["email"]
    },
    "resume_details": {
        "email_extracted": resume_email,
        "phone": resume_phone,
        "skills": resume_skills
    }
}

# Print JSON
print(json.dumps(output, indent=4))

# Save JSON
with open("output.json", "w") as f:
    json.dump(output, f, indent=4)

print("Output saved to output.json")