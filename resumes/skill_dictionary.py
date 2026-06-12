"""
Predefined skill dictionaries for resume parsing and extraction.
"""

SKILL_DICTIONARY = {
    'Programming': [
        'Python', 'Java', 'C++', 'C', 'JavaScript', 'TypeScript', 'Go', 'Rust',
        'Kotlin', 'Swift', 'Ruby', 'PHP', 'R', 'Scala', 'MATLAB',
    ],
    'Databases': [
        'SQL', 'MySQL', 'PostgreSQL', 'MongoDB', 'SQLite', 'Oracle', 'Redis',
        'Firebase', 'Cassandra', 'DBMS',
    ],
    'AI': [
        'Machine Learning', 'Deep Learning', 'TensorFlow', 'PyTorch', 'NLP',
        'Computer Vision', 'Scikit-learn', 'Keras', 'OpenCV', 'Statistics',
        'Data Analysis', 'Pandas', 'NumPy',
    ],
    'Web': [
        'HTML', 'CSS', 'React', 'Angular', 'Vue.js', 'Django', 'Flask',
        'Node.js', 'Express.js', 'Bootstrap', 'REST API', 'GraphQL',
    ],
    'Cloud': [
        'AWS', 'Azure', 'Google Cloud', 'GCP', 'Docker', 'Kubernetes',
        'Terraform', 'CI/CD', 'Jenkins',
    ],
    'DevOps': [
        'Linux', 'Git', 'GitHub', 'GitLab', 'Ansible', 'DevOps',
    ],
    'Software Engineering': [
        'DSA', 'OOP', 'Data Structures', 'Algorithms', 'System Design',
        'Agile', 'Scrum', 'Microservices',
    ],
    'Cybersecurity': [
        'Networking', 'Ethical Hacking', 'SIEM', 'Cybersecurity',
        'Penetration Testing', 'Firewall', 'Cryptography',
    ],
    'Data Visualization': [
        'Power BI', 'Tableau', 'Matplotlib', 'Seaborn', 'Excel',
    ],
    'Mobile': [
        'Android', 'iOS', 'React Native', 'Flutter',
    ],
}

# Flat list of all skills for quick lookup
ALL_SKILLS = []
for category_skills in SKILL_DICTIONARY.values():
    ALL_SKILLS.extend(category_skills)

# Aliases map common resume variants to canonical skill names
SKILL_ALIASES = {
    'ml': 'Machine Learning',
    'ai': 'Machine Learning',
    'artificial intelligence': 'Machine Learning',
    'dl': 'Deep Learning',
    'natural language processing': 'NLP',
    'js': 'JavaScript',
    'ts': 'TypeScript',
    'react.js': 'React',
    'reactjs': 'React',
    'node': 'Node.js',
    'nodejs': 'Node.js',
    'amazon web services': 'AWS',
    'microsoft azure': 'Azure',
    'google cloud platform': 'Google Cloud',
    'k8s': 'Kubernetes',
    'object oriented programming': 'OOP',
    'data structures and algorithms': 'DSA',
    'database management': 'DBMS',
    'powerbi': 'Power BI',
    'power bi': 'Power BI',
    'tensorflow': 'TensorFlow',
    'pytorch': 'PyTorch',
    'scikit learn': 'Scikit-learn',
    'sklearn': 'Scikit-learn',
}

DEGREE_KEYWORDS = [
    'B.Tech', 'B.E.', 'B.E', 'Bachelor of Technology', 'Bachelor of Engineering',
    'M.Tech', 'M.E.', 'Master of Technology', 'B.Sc', 'M.Sc', 'BCA', 'MCA',
    'Computer Science', 'Information Technology', 'Electronics',
]

CERTIFICATION_KEYWORDS = [
    'certified', 'certification', 'certificate', 'AWS Certified',
    'Google Cloud', 'Microsoft Certified', 'Coursera', 'Udacity', 'NPTEL',
    'Oracle Certified', 'Cisco', 'CompTIA',
]

PROJECT_KEYWORDS = [
    'project', 'developed', 'built', 'designed', 'implemented', 'created',
    'portfolio', 'github.com', 'gitlab.com',
]

INTERNSHIP_KEYWORDS = [
    'intern', 'internship', 'trainee', 'industrial training', 'summer training',
]
