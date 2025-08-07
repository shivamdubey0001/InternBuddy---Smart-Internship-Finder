"""
resume_builder.py - Professional Resume Building Module
Contains all functions related to CV/Resume creation and formatting
"""

import os
import json
from datetime import datetime

class ResumeBuilder:
    """Main class to handle all resume building functionality"""

    def __init__(self):
        """Initialize the resume builder with default settings"""
        self.resume_data = {}
        self.templates = self.load_resume_templates()

    def load_resume_templates(self):
        """Load different resume templates for various formats"""
        templates = {
            'professional': {
                'header_style': '=',
                'section_style': '-',
                'bullet_point': '•',
                'spacing': True
            },
            'modern': {
                'header_style': '━',
                'section_style': '─',
                'bullet_point': '▶',
                'spacing': True
            },
            'simple': {
                'header_style': '=',
                'section_style': '=',
                'bullet_point': '-',
                'spacing': False
            }
        }
        return templates

    def collect_personal_info(self):
        """Collect personal information from user"""
        print(f"\n{'='*40}")
        print("👤 PERSONAL INFORMATION SECTION")
        print(f"{'='*40}")
        print("📝 Please provide your basic details:")

        personal_info = {}

        # Required fields
        personal_info['full_name'] = self.get_input("👤 Full Name", required=True)
        personal_info['email'] = self.get_email_input()
        personal_info['phone'] = self.get_phone_input()
        personal_info['location'] = self.get_input("📍 City, State/Country", required=True)

        # Optional fields
        print("\n📋 Optional Information (Press Enter to skip):")
        personal_info['linkedin'] = self.get_input("🔗 LinkedIn Profile URL")
        personal_info['github'] = self.get_input("💻 GitHub Profile URL")
        personal_info['portfolio'] = self.get_input("🌐 Portfolio Website URL")
        personal_info['address'] = self.get_input("🏠 Full Address")

        self.resume_data['personal_info'] = personal_info
        print(f"\n✅ Personal information saved successfully!")
        return personal_info

    def collect_professional_summary(self):
        """Collect professional summary/objective"""
        print(f"\n{'='*40}")
        print("💼 PROFESSIONAL SUMMARY SECTION")
        print(f"{'='*40}")

        print("📝 Write a brief professional summary about yourself:")
        print("💡 Tips: Mention your field, years of experience, key skills, career goals")
        print("📏 Keep it 2-4 lines for best impact")
        print("Example: 'Computer Science student with strong programming skills in Python and Java...'")

        summary = self.get_multiline_input("📝 Your Professional Summary")

        if not summary.strip():
            summary = "Motivated and enthusiastic student seeking opportunities to apply academic knowledge in a professional environment."
            print(f"📝 Using default summary: {summary}")

        self.resume_data['professional_summary'] = summary
        print(f"\n✅ Professional summary saved!")
        return summary

    def collect_education_details(self):
        """Collect education information"""
        print(f"\n{'='*40}")
        print("🎓 EDUCATION SECTION")
        print(f"{'='*40}")

        education_list = []

        print("📚 Add your educational qualifications (most recent first):")

        while True:
            print(f"\n📖 Education Entry #{len(education_list) + 1}")
            print("-" * 30)

            education_entry = {}

            # Get education details
            education_entry['degree'] = self.get_input("🎓 Degree/Course Name", required=True)
            if not education_entry['degree']:
                break

            education_entry['institution'] = self.get_input("🏫 Institution/University Name", required=True)
            education_entry['location'] = self.get_input("📍 City, State")
            education_entry['start_year'] = self.get_year_input("📅 Start Year")
            education_entry['end_year'] = self.get_year_input("📅 End Year (or 'Present')")

            # GPA/Percentage
            grade_input = self.get_input("📊 GPA/Percentage (optional)")
            education_entry['grade'] = grade_input

            # Additional details
            education_entry['relevant_courses'] = self.get_input("📘 Relevant Coursework (optional)")
            education_entry['achievements'] = self.get_input("🏆 Academic Achievements (optional)")

            education_list.append(education_entry)

            # Ask if user wants to add more
            more_education = input("\n➕ Add another education entry? (y/n): ").strip().lower()
            if more_education != 'y':
                break

        self.resume_data['education'] = education_list
        print(f"\n✅ Education details saved! ({len(education_list)} entries)")
        return education_list

    def collect_skills(self):
        """Collect technical and soft skills"""
        print(f"\n{'='*40}")
        print("🛠️ SKILLS SECTION")
        print(f"{'='*40}")

        skills_data = {}

        # Technical Skills
        print("\n💻 TECHNICAL SKILLS:")
        print("Examples: Python, Java, HTML/CSS, React, SQL, Data Analysis, etc.")
        technical_skills = self.get_input("🔧 Technical Skills (separate with commas)")

        # Programming Languages
        print("\n🖥️ PROGRAMMING LANGUAGES:")
        programming_langs = self.get_input("💻 Programming Languages")

        # Tools & Technologies
        print("\n⚙️ TOOLS & TECHNOLOGIES:")
        tools = self.get_input("🔨 Tools & Software")

        # Soft Skills
        print("\n🤝 SOFT SKILLS:")
        print("Examples: Leadership, Communication, Problem-solving, Teamwork, etc.")
        soft_skills = self.get_input("💭 Soft Skills")

        # Languages
        print("\n🗣️ LANGUAGES:")
        languages = self.get_input("🌐 Languages (e.g., English-Fluent, Hindi-Native)")

        # Store skills data
        skills_data['technical'] = technical_skills
        skills_data['programming'] = programming_langs
        skills_data['tools'] = tools
        skills_data['soft'] = soft_skills
        skills_data['languages'] = languages

        self.resume_data['skills'] = skills_data
        print(f"\n✅ Skills section completed!")
        return skills_data

    def collect_projects(self):
        """Collect project details"""
        print(f"\n{'='*40}")
        print("🚀 PROJECTS SECTION")
        print(f"{'='*40}")

        projects_list = []

        print("📁 Add your projects (academic, personal, or professional):")

        while True:
            print(f"\n🔨 Project #{len(projects_list) + 1}")
            print("-" * 25)

            project = {}

            # Basic project info
            project['name'] = self.get_input("📁 Project Name", required=True)
            if not project['name']:
                break

            project['description'] = self.get_multiline_input("📝 Project Description")
            project['technologies'] = self.get_input("🛠️ Technologies Used")
            project['duration'] = self.get_input("📅 Duration (e.g., Jan 2024 - Mar 2024)")

            # Project links
            project['github_link'] = self.get_input("💻 GitHub Repository Link")
            project['demo_link'] = self.get_input("🌐 Live Demo Link")

            # Key achievements
            achievements = []
            print("\n🎯 Key Achievements/Features (Press Enter twice when done):")
            while True:
                achievement = input("  • ").strip()
                if not achievement:
                    break
                achievements.append(achievement)

            project['achievements'] = achievements
            projects_list.append(project)

            # Ask for more projects
            more_projects = input("\n➕ Add another project? (y/n): ").strip().lower()
            if more_projects != 'y':
                break

        self.resume_data['projects'] = projects_list
        print(f"\n✅ Projects section completed! ({len(projects_list)} projects)")
        return projects_list

    def collect_experience(self):
        """Collect work experience/internship details"""
        print(f"\n{'='*40}")
        print("💼 WORK EXPERIENCE SECTION")
        print(f"{'='*40}")

        experience_list = []

        print("🏢 Add your work experience, internships, or part-time jobs:")

        while True:
            print(f"\n💼 Experience #{len(experience_list) + 1}")
            print("-" * 30)

            experience = {}

            # Basic info
            experience['position'] = self.get_input("💼 Job Title/Position", required=True)
            if not experience['position']:
                break

            experience['company'] = self.get_input("🏢 Company/Organization Name", required=True)
            experience['location'] = self.get_input("📍 Location")
            experience['start_date'] = self.get_input("📅 Start Date (e.g., Jan 2024)")
            experience['end_date'] = self.get_input("📅 End Date (or 'Present')")

            # Job description and responsibilities
            print("\n📋 Job Responsibilities (Press Enter twice when done):")
            responsibilities = []
            while True:
                responsibility = input("  • ").strip()
                if not responsibility:
                    break
                responsibilities.append(responsibility)

            experience['responsibilities'] = responsibilities
            experience['achievements'] = self.get_input("🏆 Key Achievements")

            experience_list.append(experience)

            # Ask for more experience
            more_exp = input("\n➕ Add another experience? (y/n): ").strip().lower()
            if more_exp != 'y':
                break

        self.resume_data['experience'] = experience_list
        print(f"\n✅ Experience section completed! ({len(experience_list)} entries)")
        return experience_list

    def collect_certifications(self):
        """Collect certifications and courses"""
        print(f"\n{'='*40}")
        print("📜 CERTIFICATIONS & COURSES SECTION")
        print(f"{'='*40}")

        certifications = []

        print("🏆 Add your certifications, online courses, or achievements:")

        while True:
            cert_name = self.get_input(f"📜 Certification #{len(certifications) + 1} Name")
            if not cert_name:
                break

            issuer = self.get_input("🏢 Issuing Organization")
            date = self.get_input("📅 Date Obtained")
            credential_id = self.get_input("🆔 Credential ID (optional)")

            certification = {
                'name': cert_name,
                'issuer': issuer,
                'date': date,
                'credential_id': credential_id
            }

            certifications.append(certification)

            more_certs = input("\n➕ Add another certification? (y/n): ").strip().lower()
            if more_certs != 'y':
                break

        self.resume_data['certifications'] = certifications
        print(f"\n✅ Certifications section completed! ({len(certifications)} entries)")
        return certifications

    def choose_resume_template(self):
        """Let user choose resume template"""
        print(f"\n{'='*40}")
        print("🎨 CHOOSE RESUME TEMPLATE")
        print(f"{'='*40}")

        print("📋 Available Templates:")
        print("1. 💼 Professional (Clean and formal)")
        print("2. 🌟 Modern (Stylish with special characters)")
        print("3. 📄 Simple (Minimalist design)")

        while True:
            choice = input("\n🎨 Choose template (1-3): ").strip()
            if choice == '1':
                return 'professional'
            elif choice == '2':
                return 'modern'
            elif choice == '3':
                return 'simple'
            else:
                print("⚠️  Please choose 1, 2, or 3")

    def generate_resume_file(self, template='professional'):
        """Generate the final resume file"""
        if not self.resume_data:
            print("❌ No resume data available. Please build your resume first.")
            return None

        try:
            # Get personal info for filename
            name = self.resume_data.get('personal_info', {}).get('full_name', 'Resume')
            filename = f"{name.replace(' ', '_')}_Resume.txt"

            template_style = self.templates[template]

            with open(filename, 'w', encoding='utf-8') as file:
                self.write_resume_content(file, template_style)

            print(f"\n🎉 SUCCESS! Your professional resume has been created!")
            print(f"📁 File saved as: {filename}")
            print(f"📏 File size: {self.get_file_size(filename)}")
            print(f"🎨 Template used: {template.title()}")

            return filename

        except Exception as e:
            print(f"❌ Error creating resume file: {e}")
            return None

    def write_resume_content(self, file, template_style):
        """Write formatted resume content to file"""
        header_char = template_style['header_style']
        section_char = template_style['section_style']
        bullet = template_style['bullet_point']
        spacing = template_style['spacing']

        # Header Section
        personal = self.resume_data.get('personal_info', {})
        name = personal.get('full_name', '').upper()

        file.write(header_char * 60 + "\n")
        file.write(f"{name:^60}\n")
        file.write(header_char * 60 + "\n\n")

        # Contact Information
        contact_info = []
        if personal.get('email'):
            contact_info.append(f"📧 {personal['email']}")
        if personal.get('phone'):
            contact_info.append(f"📱 {personal['phone']}")
        if personal.get('location'):
            contact_info.append(f"📍 {personal['location']}")

        for info in contact_info:
            file.write(f"{info:^60}\n")

        # Links
        links = []
        if personal.get('linkedin'):
            links.append(f"🔗 LinkedIn: {personal['linkedin']}")
        if personal.get('github'):
            links.append(f"💻 GitHub: {personal['github']}")
        if personal.get('portfolio'):
            links.append(f"🌐 Portfolio: {personal['portfolio']}")

        if links:
            file.write("\n")
            for link in links:
                file.write(f"{link:^60}\n")

        file.write("\n" + "=" * 60 + "\n\n")

        # Professional Summary
        if self.resume_data.get('professional_summary'):
            self.write_section(file, "PROFESSIONAL SUMMARY", 
                             self.resume_data['professional_summary'], 
                             section_char, spacing)

        # Experience
        if self.resume_data.get('experience'):
            file.write("WORK EXPERIENCE\n")
            file.write(section_char * 15 + "\n")
            for exp in self.resume_data['experience']:
                file.write(f"\n{bullet} {exp.get('position', '')} | {exp.get('company', '')}\n")
                if exp.get('location') or exp.get('start_date'):
                    file.write(f"  {exp.get('location', '')} | {exp.get('start_date', '')} - {exp.get('end_date', '')}\n")

                for resp in exp.get('responsibilities', []):
                    file.write(f"  - {resp}\n")

                if exp.get('achievements'):
                    file.write(f"  🏆 {exp['achievements']}\n")

            if spacing:
                file.write("\n")

        # Projects
        if self.resume_data.get('projects'):
            file.write("PROJECTS\n")
            file.write(section_char * 8 + "\n")
            for project in self.resume_data['projects']:
                file.write(f"\n{bullet} {project.get('name', '')}\n")
                if project.get('duration'):
                    file.write(f"  Duration: {project['duration']}\n")
                if project.get('description'):
                    file.write(f"  Description: {project['description']}\n")
                if project.get('technologies'):
                    file.write(f"  Technologies: {project['technologies']}\n")

                for achievement in project.get('achievements', []):
                    file.write(f"  - {achievement}\n")

                if project.get('github_link'):
                    file.write(f"  💻 Code: {project['github_link']}\n")
                if project.get('demo_link'):
                    file.write(f"  🌐 Demo: {project['demo_link']}\n")

            if spacing:
                file.write("\n")

        # Education
        if self.resume_data.get('education'):
            file.write("EDUCATION\n")
            file.write(section_char * 9 + "\n")
            for edu in self.resume_data['education']:
                file.write(f"\n{bullet} {edu.get('degree', '')}\n")
                file.write(f"  {edu.get('institution', '')}")
                if edu.get('location'):
                    file.write(f" | {edu['location']}")
                if edu.get('start_year') or edu.get('end_year'):
                    file.write(f" | {edu.get('start_year', '')}-{edu.get('end_year', '')}")
                file.write("\n")

                if edu.get('grade'):
                    file.write(f"  Grade: {edu['grade']}\n")
                if edu.get('relevant_courses'):
                    file.write(f"  Relevant Coursework: {edu['relevant_courses']}\n")
                if edu.get('achievements'):
                    file.write(f"  🏆 {edu['achievements']}\n")

            if spacing:
                file.write("\n")

        # Skills
        if self.resume_data.get('skills'):
            skills = self.resume_data['skills']
            file.write("TECHNICAL SKILLS\n")
            file.write(section_char * 16 + "\n")

            if skills.get('programming'):
                file.write(f"Programming Languages: {skills['programming']}\n")
            if skills.get('technical'):
                file.write(f"Technical Skills: {skills['technical']}\n")
            if skills.get('tools'):
                file.write(f"Tools & Technologies: {skills['tools']}\n")
            if skills.get('soft'):
                file.write(f"Soft Skills: {skills['soft']}\n")
            if skills.get('languages'):
                file.write(f"Languages: {skills['languages']}\n")

            if spacing:
                file.write("\n")

        # Certifications
        if self.resume_data.get('certifications'):
            file.write("CERTIFICATIONS\n")
            file.write(section_char * 14 + "\n")
            for cert in self.resume_data['certifications']:
                file.write(f"\n{bullet} {cert.get('name', '')}\n")
                if cert.get('issuer'):
                    file.write(f"  Issued by: {cert['issuer']}")
                if cert.get('date'):
                    file.write(f" | {cert['date']}")
                file.write("\n")
                if cert.get('credential_id'):
                    file.write(f"  Credential ID: {cert['credential_id']}\n")

        # Footer
        file.write(f"\n{header_char * 60}\n")
        file.write(f"Generated by InternBuddy Resume Builder on {datetime.now().strftime('%B %d, %Y')}\n")
        file.write(f"{header_char * 60}\n")

    def write_section(self, file, title, content, section_char, spacing):
        """Helper method to write a section"""
        file.write(f"{title}\n")
        file.write(section_char * len(title) + "\n")
        file.write(f"{content}\n")
        if spacing:
            file.write("\n")

    # Helper Methods
    def get_input(self, prompt, required=False):
        """Get input with validation"""
        while True:
            try:
                value = input(f"{prompt}: ").strip()
                if required and not value:
                    print(f"⚠️  This field is required. Please enter {prompt.lower()}")
                    continue
                return value
            except KeyboardInterrupt:
                print("\n\n👋 Resume building cancelled!")
                return ""
            except Exception:
                print("⚠️  Please try again.")

    def get_multiline_input(self, prompt):
        """Get multiline input"""
        print(f"{prompt}:")
        print("💡 Tip: Press Enter twice when finished")
        lines = []
        empty_lines = 0

        while empty_lines < 2:
            try:
                line = input()
                if line.strip():
                    lines.append(line)
                    empty_lines = 0
                else:
                    empty_lines += 1
            except KeyboardInterrupt:
                print("\n\n👋 Input cancelled!")
                break

        return ' '.join(lines)

    def get_email_input(self):
        """Get and validate email input"""
        while True:
            email = input("📧 Email Address: ").strip()
            if not email:
                print("⚠️  Email is required!")
                continue
            if '@' not in email or '.' not in email:
                print("⚠️  Please enter a valid email address!")
                continue
            return email

    def get_phone_input(self):
        """Get phone number input"""
        phone = input("📱 Phone Number: ").strip()
        # Basic validation - just check if it contains digits
        if phone and not any(char.isdigit() for char in phone):
            print("⚠️  Phone number should contain digits!")
        return phone

    def get_year_input(self, prompt):
        """Get year input with validation"""
        while True:
            year = input(f"{prompt}: ").strip()
            if not year:
                return year
            if year.lower() == 'present':
                return 'Present'
            try:
                year_int = int(year)
                if 1950 <= year_int <= 2030:
                    return str(year_int)
                else:
                    print("⚠️  Please enter a valid year (1950-2030)")
            except ValueError:
                print("⚠️  Please enter a valid year or 'Present'")

    def get_file_size(self, filename):
        """Get file size in readable format"""
        try:
            size_bytes = os.path.getsize(filename)
            if size_bytes < 1024:
                return f"{size_bytes} bytes"
            elif size_bytes < 1024 * 1024:
                return f"{size_bytes / 1024:.1f} KB"
            else:
                return f"{size_bytes / (1024 * 1024):.1f} MB"
        except:
            return "Unknown size"

    def save_resume_data(self, filename=None):
        """Save resume data to JSON file for future editing"""
        try:
            if not filename:
                name = self.resume_data.get('personal_info', {}).get('full_name', 'resume')
                filename = f"{name.replace(' ', '_')}_data.json"

            with open(filename, 'w', encoding='utf-8') as file:
                json.dump(self.resume_data, file, indent=2, ensure_ascii=False)

            print(f"💾 Resume data saved as: {filename}")
            return filename
        except Exception as e:
            print(f"❌ Error saving resume data: {e}")
            return None

    def load_resume_data(self, filename):
        """Load resume data from JSON file"""
        try:
            with open(filename, 'r', encoding='utf-8') as file:
                self.resume_data = json.load(file)
            print(f"📂 Resume data loaded from: {filename}")
            return True
        except Exception as e:
            print(f"❌ Error loading resume data: {e}")
            return False

def create_full_resume():
    """Main function to create a complete resume"""
    builder = ResumeBuilder()

    print("🎯 WELCOME TO PROFESSIONAL RESUME BUILDER!")
    print("📝 Let's create your perfect resume step by step!")

    try:
        # Collect all resume sections
        builder.collect_personal_info()
        builder.collect_professional_summary()
        builder.collect_education_details()
        builder.collect_skills()

        # Optional sections
        add_experience = input("\n💼 Do you have work experience to add? (y/n): ").strip().lower()
        if add_experience == 'y':
            builder.collect_experience()

        add_projects = input("\n🚀 Do you have projects to add? (y/n): ").strip().lower()
        if add_projects == 'y':
            builder.collect_projects()

        add_certs = input("\n📜 Do you have certifications to add? (y/n): ").strip().lower()
        if add_certs == 'y':
            builder.collect_certifications()

        # Choose template and generate
        template = builder.choose_resume_template()
        filename = builder.generate_resume_file(template)

        if filename:
            # Save data for future editing
            builder.save_resume_data()

            print(f"\n🎉 CONGRATULATIONS! Your resume is ready!")
            print(f"📄 You can now use '{filename}' for job applications!")
            print(f"💡 Tip: Customize it for each job application for best results!")

        return builder

    except KeyboardInterrupt:
        print("\n\n👋 Resume building cancelled! Your progress is saved.")
        return builder
    except Exception as e:
        print(f"\n❌ An error occurred: {e}")
        return None

if __name__ == "__main__":
    create_full_resume()