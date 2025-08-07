"""
internship_helper.py - Smart Internship Finder Module
Contains all functions related to internship searching, field suggestions, and career guidance
"""

import json
import os
from datetime import datetime
import random

class InternshipFinder:
    """Main class to handle internship finding and career guidance"""

    def __init__(self):
        """Initialize the internship finder with skill mappings and data"""
        self.user_profile = {}
        self.skill_field_mapping = self.load_skill_mappings()
        self.location_data = self.load_location_data()
        self.platform_data = self.load_platform_data()
        self.company_data = self.load_company_suggestions()
        self.salary_data = self.load_salary_expectations()

    def load_skill_mappings(self):
        """Load comprehensive skill to career field mappings"""
        return {
            # Programming & Software Development
            'python': ['Software Development', 'Data Science', 'Machine Learning', 'Backend Development'],
            'java': ['Software Development', 'Backend Development', 'Android Development', 'Enterprise Development'],
            'javascript': ['Web Development', 'Frontend Development', 'Full Stack Development'],
            'react': ['Frontend Development', 'Web Development', 'UI Development'],
            'nodejs': ['Backend Development', 'Full Stack Development', 'API Development'],
            'angular': ['Frontend Development', 'Web Development', 'Single Page Applications'],
            'vue': ['Frontend Development', 'Web Development', 'JavaScript Development'],
            'html': ['Web Development', 'Frontend Development', 'UI Development'],
            'css': ['Web Development', 'Frontend Development', 'UI/UX Design'],
            'php': ['Web Development', 'Backend Development', 'Server-side Development'],
            'c++': ['Software Development', 'System Programming', 'Game Development'],
            'c#': ['Software Development', '.NET Development', 'Game Development'],
            'swift': ['iOS Development', 'Mobile App Development', 'Apple Ecosystem'],
            'kotlin': ['Android Development', 'Mobile App Development', 'Modern Java'],
            'flutter': ['Mobile App Development', 'Cross-platform Development'],
            'react native': ['Mobile App Development', 'Cross-platform Development'],

            # Data & Analytics
            'data science': ['Data Science', 'Machine Learning', 'Data Analytics'],
            'machine learning': ['Machine Learning', 'AI Development', 'Data Science'],
            'artificial intelligence': ['AI Development', 'Machine Learning', 'Research & Development'],
            'deep learning': ['Deep Learning', 'AI Research', 'Neural Networks'],
            'data analysis': ['Data Analytics', 'Business Intelligence', 'Market Research'],
            'sql': ['Database Management', 'Data Analytics', 'Backend Development'],
            'tableau': ['Data Visualization', 'Business Intelligence', 'Data Analytics'],
            'power bi': ['Business Intelligence', 'Data Visualization', 'Microsoft Analytics'],
            'excel': ['Data Analysis', 'Business Analytics', 'Financial Analysis'],
            'r programming': ['Statistical Analysis', 'Data Science', 'Research Analytics'],
            'statistics': ['Data Science', 'Market Research', 'Quality Assurance'],

            # Design & Creative
            'graphic design': ['Graphic Design', 'Visual Communication', 'Creative Services'],
            'ui design': ['UI/UX Design', 'Product Design', 'Digital Design'],
            'ux design': ['UI/UX Design', 'User Research', 'Product Design'],
            'photoshop': ['Graphic Design', 'Photo Editing', 'Creative Design'],
            'illustrator': ['Graphic Design', 'Logo Design', 'Vector Graphics'],
            'figma': ['UI/UX Design', 'Prototype Development', 'Design Systems'],
            'sketch': ['UI Design', 'Mobile Design', 'Web Design'],
            'video editing': ['Video Production', 'Content Creation', 'Media Production'],
            'animation': ['Animation', 'Motion Graphics', 'Video Production'],
            '3d modeling': ['3D Design', 'Game Development', 'Architecture Visualization'],

            # Marketing & Business
            'digital marketing': ['Digital Marketing', 'Online Marketing', 'Growth Marketing'],
            'social media': ['Social Media Marketing', 'Content Marketing', 'Brand Management'],
            'content writing': ['Content Writing', 'Content Marketing', 'Copywriting'],
            'seo': ['SEO Specialist', 'Digital Marketing', 'Content Optimization'],
            'google ads': ['PPC Marketing', 'Digital Advertising', 'Performance Marketing'],
            'facebook ads': ['Social Media Advertising', 'Digital Marketing', 'Brand Marketing'],
            'email marketing': ['Email Marketing', 'Marketing Automation', 'Customer Engagement'],
            'marketing': ['Marketing', 'Brand Management', 'Business Development'],
            'sales': ['Sales', 'Business Development', 'Customer Relations'],
            'business analysis': ['Business Analysis', 'Process Improvement', 'Strategy'],
            'project management': ['Project Management', 'Operations', 'Team Leadership'],

            # Finance & Accounting
            'finance': ['Finance', 'Investment Banking', 'Financial Analysis'],
            'accounting': ['Accounting', 'Financial Reporting', 'Audit'],
            'financial analysis': ['Financial Analysis', 'Investment Research', 'Corporate Finance'],
            'investment': ['Investment Analysis', 'Portfolio Management', 'Wealth Management'],
            'banking': ['Banking', 'Financial Services', 'Credit Analysis'],
            'insurance': ['Insurance', 'Risk Management', 'Actuarial Science'],

            # Operations & Management
            'operations': ['Operations Management', 'Supply Chain', 'Process Optimization'],
            'supply chain': ['Supply Chain Management', 'Logistics', 'Operations'],
            'logistics': ['Logistics', 'Supply Chain', 'Transportation Management'],
            'quality assurance': ['Quality Assurance', 'Process Improvement', 'Testing'],
            'human resources': ['Human Resources', 'Talent Acquisition', 'Employee Relations'],
            'consulting': ['Management Consulting', 'Business Consulting', 'Strategy Consulting'],

            # Research & Academia
            'research': ['Research & Development', 'Academic Research', 'Market Research'],
            'writing': ['Content Writing', 'Technical Writing', 'Research Writing'],
            'editing': ['Content Editing', 'Copy Editing', 'Publishing'],
            'teaching': ['Education', 'Training & Development', 'Academic Support'],

            # Healthcare & Life Sciences
            'healthcare': ['Healthcare', 'Medical Research', 'Health Administration'],
            'pharmacy': ['Pharmaceutical', 'Drug Development', 'Healthcare'],
            'biotechnology': ['Biotechnology', 'Life Sciences', 'Research & Development'],
            'medical': ['Medical Field', 'Healthcare Services', 'Clinical Research'],

            # Engineering & Technical
            'mechanical engineering': ['Mechanical Engineering', 'Manufacturing', 'Product Development'],
            'electrical engineering': ['Electrical Engineering', 'Electronics', 'Power Systems'],
            'civil engineering': ['Civil Engineering', 'Construction', 'Infrastructure'],
            'chemical engineering': ['Chemical Engineering', 'Process Engineering', 'Manufacturing'],
            'automobile': ['Automotive Industry', 'Mechanical Engineering', 'Manufacturing'],

            # General & Soft Skills
            'communication': ['Communications', 'Public Relations', 'Marketing'],
            'leadership': ['Management', 'Team Leadership', 'Business Development'],
            'problem solving': ['Consulting', 'Business Analysis', 'Operations'],
            'teamwork': ['General Management', 'Operations', 'Human Resources']
        }

    def load_location_data(self):
        """Load location-specific information for Indian cities"""
        return {
            'bangalore': {
                'full_name': 'Bangalore (Bengaluru)',
                'state': 'Karnataka',
                'industries': ['IT/Software', 'Startups', 'Biotechnology', 'Aerospace', 'Research & Development'],
                'top_companies': ['Infosys', 'Wipro', 'TCS', 'Google', 'Microsoft', 'Amazon', 'Flipkart', 'Ola'],
                'avg_stipend': '15000-25000',
                'cost_of_living': 'Medium-High',
                'transport': 'Metro, Buses, Cabs'
            },
            'mumbai': {
                'full_name': 'Mumbai',
                'state': 'Maharashtra', 
                'industries': ['Finance', 'Entertainment', 'IT', 'Consulting', 'Manufacturing'],
                'top_companies': ['Reliance', 'Tata Group', 'HDFC Bank', 'ICICI Bank', 'Bollywood Studios'],
                'avg_stipend': '18000-30000',
                'cost_of_living': 'High',
                'transport': 'Local Trains, Metro, Buses, Cabs'
            },
            'delhi': {
                'full_name': 'New Delhi (NCR)',
                'state': 'Delhi',
                'industries': ['Government', 'Consulting', 'Startups', 'E-commerce', 'Media'],
                'top_companies': ['Paytm', 'Zomato', 'OYO', 'PolicyBazaar', 'Govt. Organizations'],
                'avg_stipend': '16000-28000',
                'cost_of_living': 'High',
                'transport': 'Metro, Buses, Cabs, Auto'
            },
            'hyderabad': {
                'full_name': 'Hyderabad',
                'state': 'Telangana',
                'industries': ['IT/Software', 'Pharmaceuticals', 'Biotechnology', 'Aerospace'],
                'top_companies': ['Microsoft', 'Google', 'Amazon', 'Facebook', 'Novartis', 'Dr. Reddys'],
                'avg_stipend': '14000-22000',
                'cost_of_living': 'Medium',
                'transport': 'Metro, Buses, Cabs'
            },
            'pune': {
                'full_name': 'Pune',
                'state': 'Maharashtra',
                'industries': ['IT/Software', 'Automobile', 'Manufacturing', 'Education'],
                'top_companies': ['TCS', 'Infosys', 'Bajaj', 'Mahindra', 'Persistent Systems'],
                'avg_stipend': '12000-20000',
                'cost_of_living': 'Medium',
                'transport': 'Buses, Metro (upcoming), Cabs'
            },
            'chennai': {
                'full_name': 'Chennai',
                'state': 'Tamil Nadu',
                'industries': ['Automobile', 'IT/Software', 'Healthcare', 'Manufacturing'],
                'top_companies': ['Ford', 'Hyundai', 'TCS', 'Cognizant', 'Apollo Hospitals'],
                'avg_stipend': '13000-21000',
                'cost_of_living': 'Medium',
                'transport': 'Metro, Buses, Cabs, Trains'
            },
            'kolkata': {
                'full_name': 'Kolkata',
                'state': 'West Bengal',
                'industries': ['IT/Software', 'Banking', 'Jute & Textiles', 'Steel'],
                'top_companies': ['TCS', 'Wipro', 'ITC', 'Coal India', 'Haldia Petrochemicals'],
                'avg_stipend': '10000-18000',
                'cost_of_living': 'Low-Medium',
                'transport': 'Metro, Buses, Trams, Cabs'
            },
            'ahmedabad': {
                'full_name': 'Ahmedabad',
                'state': 'Gujarat',
                'industries': ['Textiles', 'Chemicals', 'Pharmaceuticals', 'Engineering'],
                'top_companies': ['Adani Group', 'Torrent Group', 'Zydus Cadila', 'Nirma'],
                'avg_stipend': '11000-19000',
                'cost_of_living': 'Low-Medium',
                'transport': 'BRTS, Buses, Cabs, Metro (upcoming)'
            },
            'remote': {
                'full_name': 'Remote Work',
                'state': 'Pan-India',
                'industries': ['IT/Software', 'Digital Marketing', 'Content Creation', 'Design', 'Consulting'],
                'top_companies': ['Tech Startups', 'Digital Agencies', 'Freelance Platforms'],
                'avg_stipend': '8000-25000',
                'cost_of_living': 'Variable',
                'transport': 'Not Applicable'
            }
        }

    def load_platform_data(self):
        """Load information about internship platforms"""
        return {
            'internshala': {
                'name': 'Internshala',
                'url': 'www.internshala.com',
                'description': 'India\'s largest internship platform',
                'best_for': ['Students', 'Fresh Graduates', 'All Fields'],
                'features': ['Verified Companies', 'Certificates', 'Training Courses'],
                'rating': '4.5/5',
                'tip': 'Complete your profile 100% and apply early for better chances'
            },
            'linkedin': {
                'name': 'LinkedIn Jobs',
                'url': 'linkedin.com/jobs',
                'description': 'Professional networking platform with job listings',
                'best_for': ['Networking', 'Corporate Internships', 'Professional Roles'],
                'features': ['Professional Network', 'Company Insights', 'Skill Assessments'],
                'rating': '4.7/5',
                'tip': 'Build a strong profile and connect with professionals in your field'
            },
            'naukri': {
                'name': 'Naukri.com Campus',
                'url': 'naukri.com',
                'description': 'Leading job portal with dedicated campus section',
                'best_for': ['Campus Placements', 'Entry Level', 'Corporate Jobs'],
                'features': ['Resume Builder', 'Job Alerts', 'Company Reviews'],
                'rating': '4.3/5',
                'tip': 'Use relevant keywords and keep updating your profile'
            },
            'indeed': {
                'name': 'Indeed India',
                'url': 'indeed.co.in',
                'description': 'Global job search engine with Indian listings',
                'best_for': ['Wide Range of Jobs', 'Quick Applications', 'All Industries'],
                'features': ['Job Alerts', 'Company Reviews', 'Salary Insights'],
                'rating': '4.4/5',
                'tip': 'Set up job alerts and apply within 24-48 hours of posting'
            },
            'glassdoor': {
                'name': 'Glassdoor',
                'url': 'glassdoor.co.in',
                'description': 'Company reviews and job search platform',
                'best_for': ['Company Research', 'Salary Information', 'Interview Prep'],
                'features': ['Company Reviews', 'Salary Data', 'Interview Questions'],
                'rating': '4.2/5',
                'tip': 'Research companies thoroughly before applying'
            },
            'angellist': {
                'name': 'AngelList (Wellfound)',
                'url': 'wellfound.com',
                'description': 'Startup focused job platform',
                'best_for': ['Startups', 'Tech Roles', 'Equity-based Roles'],
                'features': ['Startup Directory', 'Equity Information', 'Direct Contact'],
                'rating': '4.1/5',
                'tip': 'Perfect for those wanting to work in fast-paced startup environment'
            }
        }

    def load_company_suggestions(self):
        """Load company suggestions based on fields"""
        return {
            'Software Development': {
                'mnc': ['Google', 'Microsoft', 'Amazon', 'Meta', 'Apple', 'Netflix'],
                'indian': ['TCS', 'Infosys', 'Wipro', 'HCL', 'Tech Mahindra', 'Mindtree'],
                'startups': ['Flipkart', 'Paytm', 'Zomato', 'Swiggy', 'Ola', 'BYJU\'S'],
                'product': ['Freshworks', 'Zoho', 'InMobi', 'Mu Sigma', 'Druva']
            },
            'Data Science': {
                'mnc': ['IBM', 'Oracle', 'SAS', 'Tableau', 'Palantir'],
                'indian': ['Jio', 'Flipkart', 'Ola', 'Paytm', 'PolicyBazaar'],
                'startups': ['Fractal Analytics', 'LatentView', 'Tiger Analytics'],
                'consulting': ['McKinsey', 'BCG', 'Bain', 'Deloitte', 'PwC']
            },
            'Digital Marketing': {
                'agencies': ['Wavemaker', 'GroupM', 'Dentsu', 'Publicis Sapient'],
                'ecommerce': ['Amazon', 'Flipkart', 'Myntra', 'Nykaa', 'Big Basket'],
                'startups': ['Unacademy', 'Vedantu', 'WhiteHat Jr', 'Lido Learning'],
                'product': ['Google', 'Facebook', 'LinkedIn', 'Twitter']
            },
            'Finance': {
                'banks': ['HDFC Bank', 'ICICI Bank', 'Axis Bank', 'SBI', 'Kotak Mahindra'],
                'nbfc': ['Bajaj Finserv', 'Mahindra Finance', 'L&T Finance'],
                'fintech': ['Paytm', 'PhonePe', 'Razorpay', 'Cred', 'Zerodha'],
                'investment': ['Goldman Sachs', 'JP Morgan', 'Morgan Stanley', 'HSBC']
            },
            'UI/UX Design': {
                'product': ['Google', 'Microsoft', 'Adobe', 'Figma', 'Sketch'],
                'startups': ['Zomato', 'Swiggy', 'Ola', 'Flipkart', 'Myntra'],
                'agencies': ['Designit', 'IDEO', 'Frog Design', 'Huge'],
                'indian': ['Fractal Ink', 'Think Design', 'Pepper Square']
            }
        }

    def load_salary_expectations(self):
        """Load salary/stipend expectations by field and location"""
        return {
            'Software Development': {'min': 15000, 'max': 35000, 'avg': 25000},
            'Data Science': {'min': 18000, 'max': 40000, 'avg': 28000},
            'Digital Marketing': {'min': 8000, 'max': 20000, 'avg': 14000},
            'UI/UX Design': {'min': 12000, 'max': 25000, 'avg': 18000},
            'Finance': {'min': 15000, 'max': 30000, 'avg': 22000},
            'Content Writing': {'min': 6000, 'max': 15000, 'avg': 10000},
            'Business Development': {'min': 10000, 'max': 25000, 'avg': 17000},
            'Human Resources': {'min': 8000, 'max': 18000, 'avg': 13000},
            'Operations': {'min': 12000, 'max': 22000, 'avg': 16000},
            'Research & Development': {'min': 15000, 'max': 30000, 'avg': 22000}
        }

    def collect_user_profile(self):
        """Collect comprehensive user profile information"""
        print(f"\n{'='*50}")
        print("👤 USER PROFILE BUILDER")
        print(f"{'='*50}")
        print("📝 Let's build your profile to find perfect internships!")

        profile = {}

        # Basic Information
        print(f"\n📋 BASIC INFORMATION:")
        profile['name'] = self.get_input("👤 Your Name", required=True)
        profile['college'] = self.get_input("🎓 College/University Name")
        profile['course'] = self.get_input("📚 Course/Degree (e.g., B.Tech CSE, MBA, B.Com)")
        profile['year'] = self.get_input("📅 Current Year (e.g., 2nd Year, Final Year)")
        profile['graduation_year'] = self.get_input("🎯 Expected Graduation Year")

        # Skills Assessment
        print(f"\n🛠️ SKILLS ASSESSMENT:")
        print("💡 Enter your skills separated by commas")
        print("Examples: Python, Java, Marketing, Design, Data Analysis, etc.")

        skills_input = self.get_input("💻 Your Skills", required=True)
        profile['skills'] = [skill.strip().lower() for skill in skills_input.split(',')]

        # Experience Level
        print(f"\n💼 EXPERIENCE LEVEL:")
        print("1. Complete Fresher (No previous internships)")
        print("2. Some Experience (1-2 previous internships)")
        print("3. Experienced (3+ internships/work experience)")

        exp_choice = self.get_choice("📊 Choose your experience level", ['1', '2', '3'])
        exp_mapping = {'1': 'Fresher', '2': 'Some Experience', '3': 'Experienced'}
        profile['experience_level'] = exp_mapping[exp_choice]

        # Location Preferences
        print(f"\n📍 LOCATION PREFERENCES:")
        print("Popular cities: Bangalore, Mumbai, Delhi, Hyderabad, Pune, Chennai, Kolkata, Ahmedabad")
        print("💡 You can also choose 'remote' for work-from-home opportunities")

        location_input = self.get_input("🌍 Preferred Cities (separate multiple with commas)")
        profile['preferred_locations'] = [loc.strip().lower() for loc in location_input.split(',')]

        # Duration Preferences
        print(f"\n⏰ INTERNSHIP DURATION:")
        print("1. Short-term (1-3 months)")
        print("2. Long-term (4-6 months)") 
        print("3. Extended (6+ months)")
        print("4. Flexible (Any duration)")

        duration_choice = self.get_choice("📅 Preferred Duration", ['1', '2', '3', '4'])
        duration_mapping = {
            '1': '1-3 months', '2': '4-6 months', 
            '3': '6+ months', '4': 'Flexible'
        }
        profile['preferred_duration'] = duration_mapping[duration_choice]

        # Work Mode Preference
        print(f"\n🏢 WORK MODE PREFERENCE:")
        print("1. Office/On-site only")
        print("2. Remote/Work from home only")
        print("3. Hybrid (Mix of office and remote)")
        print("4. No preference")

        mode_choice = self.get_choice("💻 Preferred Work Mode", ['1', '2', '3', '4'])
        mode_mapping = {
            '1': 'On-site', '2': 'Remote', 
            '3': 'Hybrid', '4': 'No preference'
        }
        profile['work_mode'] = mode_mapping[mode_choice]

        # Stipend Expectations
        print(f"\n💰 STIPEND EXPECTATIONS:")
        print("1. No stipend required (Learning focused)")
        print("2. Basic stipend (₹5,000 - ₹15,000)")
        print("3. Good stipend (₹15,000 - ₹25,000)")
        print("4. High stipend (₹25,000+)")

        stipend_choice = self.get_choice("💵 Stipend Expectation", ['1', '2', '3', '4'])
        stipend_mapping = {
            '1': 'No stipend', '2': '₹5,000-15,000', 
            '3': '₹15,000-25,000', '4': '₹25,000+'
        }
        profile['stipend_expectation'] = stipend_mapping[stipend_choice]

        # Career Interests
        print(f"\n🎯 CAREER INTERESTS:")
        print("💡 What type of work excites you most?")
        interests = []

        interest_options = [
            "Problem Solving & Coding", "Creative Design & Art", "Business & Strategy",
            "Data & Analytics", "Marketing & Communication", "Research & Innovation",
            "Finance & Numbers", "People & Relationships", "Operations & Management"
        ]

        for i, interest in enumerate(interest_options, 1):
            print(f"{i}. {interest}")

        print("\nEnter the numbers of interests that match you (e.g., 1,3,5):")
        interest_choices = self.get_input("🎯 Your Interests").split(',')

        for choice in interest_choices:
            try:
                idx = int(choice.strip()) - 1
                if 0 <= idx < len(interest_options):
                    interests.append(interest_options[idx])
            except ValueError:
                continue

        profile['career_interests'] = interests

        self.user_profile = profile
        print(f"\n✅ Profile completed! Ready to find your perfect internships! 🚀")
        return profile

    def analyze_skills_and_suggest_fields(self):
        """Analyze user skills and suggest relevant career fields"""
        if not self.user_profile or not self.user_profile.get('skills'):
            print("❌ No skills found in profile!")
            return []

        skills = self.user_profile['skills']
        suggested_fields = {}

        print(f"\n🔍 ANALYZING YOUR SKILLS...")
        print(f"📊 Skills entered: {', '.join(skills).title()}")

        # Match skills with career fields
        for skill in skills:
            skill_lower = skill.lower().strip()
            for skill_key, fields in self.skill_field_mapping.items():
                if skill_key in skill_lower or skill_lower in skill_key:
                    for field in fields:
                        if field not in suggested_fields:
                            suggested_fields[field] = 0
                        suggested_fields[field] += 1

        # Sort fields by relevance (number of matching skills)
        sorted_fields = sorted(suggested_fields.items(), key=lambda x: x[1], reverse=True)

        if not sorted_fields:
            # Fallback suggestions for general skills
            fallback_fields = ['General Management', 'Business Development', 'Operations', 'Marketing']
            sorted_fields = [(field, 1) for field in fallback_fields]

        # Get top 5 most relevant fields
        top_fields = [field for field, count in sorted_fields[:5]]

        print(f"\n🎯 TOP CAREER FIELDS FOR YOU:")
        print(f"{'='*40}")

        for i, (field, match_count) in enumerate(sorted_fields[:5], 1):
            match_percentage = min(100, (match_count / len(skills)) * 100)
            print(f"{i}. {field} (Match: {match_percentage:.0f}%)")

        self.user_profile['suggested_fields'] = top_fields
        return top_fields

    def suggest_companies_and_roles(self, selected_fields):
        """Suggest companies and roles based on selected fields"""
        print(f"\n🏢 COMPANY & ROLE SUGGESTIONS")
        print(f"{'='*40}")

        all_companies = set()
        role_suggestions = {}

        for field in selected_fields:
            print(f"\n🔥 {field.upper()}:")
            print("-" * 30)

            # Get companies for this field
            field_companies = self.company_data.get(field, {})

            if field_companies:
                for category, companies in field_companies.items():
                    print(f"  {category.title()}: {', '.join(companies[:3])}")
                    all_companies.update(companies[:3])

            # Generate role suggestions
            roles = self.generate_role_suggestions(field)
            role_suggestions[field] = roles
            print(f"  Common Roles: {', '.join(roles)}")

        # Salary expectations
        print(f"\n💰 EXPECTED STIPEND RANGES:")
        print("-" * 30)

        for field in selected_fields:
            salary_info = self.salary_data.get(field)
            if salary_info:
                print(f"  {field}: ₹{salary_info['min']:,} - ₹{salary_info['max']:,} per month")

        self.user_profile['suggested_companies'] = list(all_companies)
        self.user_profile['role_suggestions'] = role_suggestions

        return list(all_companies), role_suggestions

    def generate_role_suggestions(self, field):
        """Generate specific role suggestions for each field"""
        role_mappings = {
            'Software Development': ['Software Developer Intern', 'Backend Developer Intern', 'Full Stack Developer Intern'],
            'Data Science': ['Data Science Intern', 'Data Analyst Intern', 'ML Engineer Intern'],
            'Digital Marketing': ['Digital Marketing Intern', 'Social Media Marketing Intern', 'Content Marketing Intern'],
            'UI/UX Design': ['UI/UX Design Intern', 'Product Design Intern', 'Visual Design Intern'],
            'Finance': ['Finance Intern', 'Financial Analyst Intern', 'Investment Banking Intern'],
            'Content Writing': ['Content Writer Intern', 'Copy Writer Intern', 'Technical Writer Intern'],
            'Business Development': ['Business Development Intern', 'Sales Intern', 'Strategy Intern'],
            'Human Resources': ['HR Intern', 'Talent Acquisition Intern', 'People Operations Intern'],
            'Operations': ['Operations Intern', 'Business Operations Intern', 'Process Improvement Intern'],
            'Research & Development': ['R&D Intern', 'Research Intern', 'Product Development Intern']
        }

        return role_mappings.get(field, ['Intern', 'Associate Intern', 'Junior Intern'])

    def suggest_platforms_and_search_strategy(self):
        """Suggest best platforms and search strategies"""
        print(f"\n🌐 BEST PLATFORMS FOR YOUR PROFILE")
        print(f"{'='*40}")

        # Rank platforms based on user profile
        platform_scores = {}
        user_fields = self.user_profile.get('suggested_fields', [])
        experience_level = self.user_profile.get('experience_level', 'Fresher')

        # Score platforms based on suitability
        for platform_key, platform_info in self.platform_data.items():
            score = 0

            # Base score
            score += float(platform_info['rating'].split('/')[0])

            # Experience level bonus
            if experience_level == 'Fresher' and platform_key == 'internshala':
                score += 2
            elif experience_level != 'Fresher' and platform_key in ['linkedin', 'naukri']:
                score += 1.5

            # Field relevance bonus
            for field in user_fields:
                if any(keyword in platform_info['best_for'] for keyword in ['All Fields', 'Students']):
                    score += 0.5
                if field.lower() in platform_info['description'].lower():
                    score += 1

            platform_scores[platform_key] = round(score, 2)

        # Sort platforms by score
        sorted_platforms = sorted(platform_scores.items(), key=lambda x: x[1], reverse=True)

        for i, (platform_key, score) in enumerate(sorted_platforms[:5], 1):
            platform = self.platform_data[platform_key]
            print(f"{i}. {platform['name']} (Score: {score}/10)")
            print(f"   🌐 Website: {platform['url']}")
            print(f"   📌 Best For: {', '.join(platform['best_for'])}")
            print(f"   💡 Tip: {platform['tip']}")
            print("")

        print("📢 Pro Tip: Set alerts on these platforms and apply early for better chances!\n")
        return [platform_key for platform_key, _ in sorted_platforms[:5]]

    def get_input(self, prompt, required=False):
        """Utility to get validated user input"""
        while True:
            user_input = input(f"{prompt}: ").strip()
            if user_input or not required:
                return user_input
            print("⚠️ This field is required. Please enter a valid value.")

    def get_choice(self, prompt, options):
        """Utility to get a valid choice from options"""
        while True:
            choice = input(f"{prompt} ({'/'.join(options)}): ").strip()
            if choice in options:
                return choice
            print(f"⚠️ Please enter a valid option: {', '.join(options)}")
