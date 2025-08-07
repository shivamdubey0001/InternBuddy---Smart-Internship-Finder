import os
import json
import re
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from typing import List, Dict

# ----------------------
# 1. File Operations
# ----------------------

def read_json(file_path: str) -> Dict:
    """Reads a JSON file and returns its contents as a dictionary."""
    if os.path.exists(file_path):
        with open(file_path, 'r') as file:
            return json.load(file)
    else:
        print(f"Error: {file_path} does not exist.")
        return {}

def write_json(file_path: str, data: Dict) -> None:
    """Writes data to a JSON file."""
    with open(file_path, 'w') as file:
        json.dump(data, file, indent=4)
    print(f"Data written to {file_path}")

def append_to_file(file_path: str, text: str) -> None:
    """Appends text to an existing file."""
    with open(file_path, 'a') as file:
        file.write(text + '\n')
    print(f"Appended to {file_path}")

# ----------------------
# 2. Text Processing
# ----------------------

def clean_resume_text(resume_text: str) -> str:
    """Cleans and formats resume text."""
    cleaned_text = resume_text.strip()
    cleaned_text = re.sub(r'\s+', ' ', cleaned_text)  # Remove extra whitespaces
    return cleaned_text

def extract_email(text: str) -> str:
    """Extracts email address from a text."""
    match = re.search(r'[\w\.-]+@[\w\.-]+', text)
    if match:
        return match.group(0)
    return ""

def validate_email(email: str) -> bool:
    """Validates if the email is in a correct format."""
    return bool(re.match(r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$", email))

# ----------------------
# 3. Email Handling
# ----------------------

def send_email(smtp_server: str, smtp_port: int, sender_email: str, sender_password: str,
               recipient_email: str, subject: str, body: str) -> None:
    """Sends an email."""
    try:
        # Setting up the server
        server = smtplib.SMTP(smtp_server, smtp_port)
        server.starttls()  # Secure the connection
        server.login(sender_email, sender_password)

        # Crafting the email message
        message = MIMEMultipart()
        message["From"] = sender_email
        message["To"] = recipient_email
        message["Subject"] = subject
        message.attach(MIMEText(body, "plain"))

        # Sending the email
        server.sendmail(sender_email, recipient_email, message.as_string())
        server.quit()
        print(f"Email sent to {recipient_email}")

    except Exception as e:
        print(f"Error sending email: {e}")

# ----------------------
# 4. Resume Analysis
# ----------------------

def analyze_skills(resume_text: str, skill_set: List[str]) -> Dict[str, bool]:
    """Analyzes if the resume contains any of the skills in the provided skill set."""
    result = {}
    for skill in skill_set:
        result[skill] = bool(re.search(r'\b' + re.escape(skill) + r'\b', resume_text, re.IGNORECASE))
    return result

def extract_projects(resume_text: str) -> List[str]:
    """Extracts projects listed in a resume."""
    # This is a very basic extraction. In practice, you might want to look for specific keywords or patterns
    projects = re.findall(r"(?:Project|Projects):\s*(.*?)(?:\n|$)", resume_text, re.DOTALL)
    return [project.strip() for project in projects]

# ----------------------
# 5. Data Validation
# ----------------------

def validate_resume_format(resume_text: str) -> bool:
    """Checks if the resume follows basic formatting standards (simple check)."""
    if len(resume_text) < 100:
        print("Error: Resume text seems too short. Please check the format.")
        return False
    if "Skills" not in resume_text or "Education" not in resume_text:
        print("Error: Resume is missing essential sections like Skills or Education.")
        return False
    return True

def validate_internship_application(application_data: Dict) -> bool:
    """Validates the internship application data."""
    required_fields = ["name", "email", "resume", "cover_letter"]
    for field in required_fields:
        if field not in application_data:
            print(f"Error: Missing required field: {field}")
            return False
    if not validate_email(application_data["email"]):
        print(f"Error: Invalid email format: {application_data['email']}")
        return False
    return True

# ----------------------
# 6. Utility Functions
# ----------------------

def generate_unique_id(prefix: str) -> str:
    """Generates a unique ID for a file or user."""
    import uuid
    unique_id = str(uuid.uuid4())
    return f"{prefix}-{unique_id}"

def is_file_empty(file_path: str) -> bool:
    """Checks if a file is empty."""
    return os.path.exists(file_path) and os.path.getsize(file_path) == 0

def create_directory(directory_path: str) -> None:
    """Creates a directory if it doesn't exist."""
    if not os.path.exists(directory_path):
        os.makedirs(directory_path)
        print(f"Directory created at: {directory_path}")
    else:
        print(f"Directory already exists: {directory_path}")