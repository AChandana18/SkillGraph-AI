"""
Seed career roles, skills, roadmap stages, learning resources, and topics.
"""
from django.core.management.base import BaseCommand

from careers.models import CareerRole, CareerSkill
from roadmap.models import RoadmapStage
from tracker.models import LearningResource, LearningTopic


CAREER_DATA = [
    {
        'role_name': 'Data Scientist',
        'description': 'Analyze complex data to drive business decisions using statistical methods and ML.',
        'skills': [
            ('Python', 'high'), ('SQL', 'high'), ('Statistics', 'high'),
            ('Machine Learning', 'high'), ('Power BI', 'low'),
            ('Pandas', 'medium'), ('NumPy', 'medium'), ('Data Analysis', 'medium'),
        ],
        'roadmap': [
            {'skill': 'Statistics', 'project': 'Descriptive Stats on Sales Dataset', 'certification': 'Statistics with Python - Coursera', 'duration': '4 weeks'},
            {'skill': 'Machine Learning', 'project': 'House Price Prediction Model', 'certification': 'ML Specialization - Coursera', 'duration': '6 weeks'},
            {'skill': 'Power BI', 'project': 'Interactive Sales Dashboard', 'certification': 'PL-300 Microsoft Power BI', 'duration': '3 weeks'},
            {'skill': 'Data Science Project', 'project': 'End-to-End Data Science Capstone', 'certification': 'IBM Data Science Professional', 'duration': '8 weeks'},
            {'skill': 'Certification', 'project': 'Kaggle Competition Entry', 'certification': 'Google Data Analytics Certificate', 'duration': '4 weeks'},
        ],
    },
    {
        'role_name': 'AI/ML Engineer',
        'description': 'Design and deploy machine learning models and AI systems at scale.',
        'skills': [
            ('Python', 'high'), ('Machine Learning', 'high'), ('Deep Learning', 'high'),
            ('TensorFlow', 'high'), ('NLP', 'medium'), ('PyTorch', 'medium'),
        ],
        'roadmap': [
            {'skill': 'Machine Learning', 'project': 'Classification Model Pipeline', 'certification': 'Andrew Ng ML Course', 'duration': '6 weeks'},
            {'skill': 'Deep Learning', 'project': 'Image Classification with CNN', 'certification': 'Deep Learning Specialization', 'duration': '8 weeks'},
            {'skill': 'TensorFlow', 'project': 'Deploy TF Model with TF Serving', 'certification': 'TensorFlow Developer Certificate', 'duration': '4 weeks'},
            {'skill': 'NLP', 'project': 'Sentiment Analysis Chatbot', 'certification': 'NLP with Transformers', 'duration': '6 weeks'},
            {'skill': 'Certification', 'project': 'Production ML System', 'certification': 'AWS ML Specialty', 'duration': '4 weeks'},
        ],
    },
    {
        'role_name': 'Software Engineer',
        'description': 'Build robust software applications using core CS fundamentals and best practices.',
        'skills': [
            ('DSA', 'high'), ('OOP', 'high'), ('DBMS', 'high'),
            ('Git', 'high'), ('Java', 'medium'), ('Python', 'medium'),
        ],
        'roadmap': [
            {'skill': 'DSA', 'project': 'LeetCode 100 Problems', 'certification': 'AlgoExpert Course', 'duration': '8 weeks'},
            {'skill': 'OOP', 'project': 'Library Management System', 'certification': 'OOP in Java - Udemy', 'duration': '3 weeks'},
            {'skill': 'DBMS', 'project': 'E-Commerce Database Design', 'certification': 'Database Design - Coursera', 'duration': '4 weeks'},
            {'skill': 'Git', 'project': 'Open Source Contribution', 'certification': 'GitHub Foundations', 'duration': '2 weeks'},
            {'skill': 'Certification', 'project': 'Full Stack Mini Project', 'certification': 'Oracle Java SE Certification', 'duration': '6 weeks'},
        ],
    },
    {
        'role_name': 'Full Stack Developer',
        'description': 'Develop complete web applications from frontend to backend.',
        'skills': [
            ('HTML', 'high'), ('CSS', 'high'), ('JavaScript', 'high'),
            ('React', 'high'), ('Django', 'high'), ('Node.js', 'medium'),
        ],
        'roadmap': [
            {'skill': 'HTML', 'project': 'Responsive Portfolio Page', 'certification': 'HTML/CSS - freeCodeCamp', 'duration': '2 weeks'},
            {'skill': 'CSS', 'project': 'CSS Grid Dashboard Layout', 'certification': 'Advanced CSS - Udemy', 'duration': '3 weeks'},
            {'skill': 'JavaScript', 'project': 'Todo App with Local Storage', 'certification': 'JavaScript Algorithms - freeCodeCamp', 'duration': '4 weeks'},
            {'skill': 'React', 'project': 'E-Commerce Frontend', 'certification': 'React - The Complete Guide', 'duration': '6 weeks'},
            {'skill': 'Django', 'project': 'Full Stack Blog Application', 'certification': 'Django for Everybody', 'duration': '6 weeks'},
        ],
    },
    {
        'role_name': 'Cloud Engineer',
        'description': 'Design, deploy, and manage cloud infrastructure and services.',
        'skills': [
            ('AWS', 'high'), ('Linux', 'high'), ('Docker', 'high'),
            ('Kubernetes', 'high'), ('Terraform', 'medium'), ('CI/CD', 'medium'),
        ],
        'roadmap': [
            {'skill': 'Linux', 'project': 'Shell Scripting Automation', 'certification': 'Linux Foundation LFCS', 'duration': '4 weeks'},
            {'skill': 'AWS', 'project': 'Deploy 3-Tier Architecture on AWS', 'certification': 'AWS Solutions Architect Associate', 'duration': '8 weeks'},
            {'skill': 'Docker', 'project': 'Containerize Django Application', 'certification': 'Docker Certified Associate', 'duration': '3 weeks'},
            {'skill': 'Kubernetes', 'project': 'K8s Cluster Deployment', 'certification': 'CKA - Certified Kubernetes Admin', 'duration': '6 weeks'},
            {'skill': 'Certification', 'project': 'Cloud Migration Project', 'certification': 'AWS DevOps Engineer', 'duration': '4 weeks'},
        ],
    },
    {
        'role_name': 'Cybersecurity Analyst',
        'description': 'Protect organizations from cyber threats through monitoring and analysis.',
        'skills': [
            ('Linux', 'high'), ('Networking', 'high'), ('Ethical Hacking', 'high'),
            ('SIEM', 'high'), ('Cryptography', 'medium'), ('Firewall', 'low'),
        ],
        'roadmap': [
            {'skill': 'Networking', 'project': 'Network Topology Lab with Wireshark', 'certification': 'CompTIA Network+', 'duration': '6 weeks'},
            {'skill': 'Linux', 'project': 'Linux Hardening Script', 'certification': 'CompTIA Linux+', 'duration': '4 weeks'},
            {'skill': 'Ethical Hacking', 'project': 'Penetration Test on DVWA', 'certification': 'CEH - Certified Ethical Hacker', 'duration': '8 weeks'},
            {'skill': 'SIEM', 'project': 'Log Analysis with Splunk/ELK', 'certification': 'Splunk Core Certified User', 'duration': '4 weeks'},
            {'skill': 'Certification', 'project': 'Security Audit Report', 'certification': 'CompTIA Security+', 'duration': '6 weeks'},
        ],
    },
]


RESOURCE_DATA = {
    # ── Data Scientist ──
    'Statistics': {
        'course_name': 'Statistics with Python — Coursera',
        'youtube_link': 'https://www.youtube.com/watch?v=xxpc-HPKN28',
        'practice_platform': 'Khan Academy Statistics',
        'project_name': 'Descriptive Stats on Sales Dataset',
        'estimated_duration': '4 weeks',
        'topics': [
            'Descriptive Statistics (Mean, Median, Mode)',
            'Probability Distributions',
            'Hypothesis Testing',
            'Correlation and Regression',
            'Data Visualization with Matplotlib',
        ],
    },
    'Machine Learning': {
        'course_name': 'ML Specialization — Andrew Ng (Coursera)',
        'youtube_link': 'https://www.youtube.com/watch?v=i_LwzRVP7bg',
        'practice_platform': 'Kaggle Learn',
        'project_name': 'House Price Prediction Model',
        'estimated_duration': '6 weeks',
        'topics': [
            'Supervised vs Unsupervised Learning',
            'Linear & Logistic Regression',
            'Decision Trees & Random Forests',
            'Model Evaluation Metrics',
            'Feature Engineering',
            'Cross Validation & Hyperparameter Tuning',
        ],
    },
    'Power BI': {
        'course_name': 'PL-300 Microsoft Power BI',
        'youtube_link': 'https://www.youtube.com/watch?v=AGrl-H87pRU',
        'practice_platform': 'Microsoft Learn',
        'project_name': 'Interactive Sales Dashboard',
        'estimated_duration': '3 weeks',
        'topics': [
            'Power BI Desktop Basics',
            'Data Modeling & Relationships',
            'DAX Formulas',
            'Building Interactive Dashboards',
            'Publishing & Sharing Reports',
        ],
    },
    'Data Science Project': {
        'course_name': 'IBM Data Science Professional Certificate',
        'youtube_link': 'https://www.youtube.com/watch?v=ua-CiDNNj30',
        'practice_platform': 'Kaggle Competitions',
        'project_name': 'End-to-End Data Science Capstone',
        'estimated_duration': '8 weeks',
        'topics': [
            'Problem Definition & Data Collection',
            'Exploratory Data Analysis (EDA)',
            'Data Cleaning & Preprocessing',
            'Model Building & Selection',
            'Model Deployment (Flask/Streamlit)',
            'Project Documentation & Presentation',
        ],
    },
    # ── AI/ML Engineer ──
    'Deep Learning': {
        'course_name': 'Deep Learning Specialization — Coursera',
        'youtube_link': 'https://www.youtube.com/watch?v=VyWAvY2CF9c',
        'practice_platform': 'fast.ai',
        'project_name': 'Image Classification with CNN',
        'estimated_duration': '8 weeks',
        'topics': [
            'Neural Network Fundamentals',
            'Activation Functions & Backpropagation',
            'Convolutional Neural Networks (CNN)',
            'Recurrent Neural Networks (RNN/LSTM)',
            'Transfer Learning',
            'Regularization & Optimization',
        ],
    },
    'TensorFlow': {
        'course_name': 'TensorFlow Developer Certificate — Google',
        'youtube_link': 'https://www.youtube.com/watch?v=tPYj3fFJGjk',
        'practice_platform': 'TensorFlow Playground',
        'project_name': 'Deploy TF Model with TF Serving',
        'estimated_duration': '4 weeks',
        'topics': [
            'TensorFlow Basics & Tensors',
            'Building Models with tf.keras',
            'Data Pipelines with tf.data',
            'Model Training & Callbacks',
            'Model Saving & Serving',
        ],
    },
    'NLP': {
        'course_name': 'NLP with Transformers — Hugging Face',
        'youtube_link': 'https://www.youtube.com/watch?v=fNxaJsNG3-s',
        'practice_platform': 'Hugging Face Hub',
        'project_name': 'Sentiment Analysis Chatbot',
        'estimated_duration': '6 weeks',
        'topics': [
            'Text Preprocessing & Tokenization',
            'Word Embeddings (Word2Vec, GloVe)',
            'Sequence Models (RNN, LSTM)',
            'Transformers & Attention Mechanism',
            'Fine-tuning Pre-trained Models (BERT)',
            'Building a Chatbot / Text Classifier',
        ],
    },
    # ── Software Engineer ──
    'DSA': {
        'course_name': 'AlgoExpert / Striver A2Z DSA',
        'youtube_link': 'https://www.youtube.com/watch?v=0bHoB32fuj0',
        'practice_platform': 'LeetCode',
        'project_name': 'LeetCode 100 Problems',
        'estimated_duration': '8 weeks',
        'topics': [
            'Arrays & Strings',
            'Linked Lists',
            'Stacks & Queues',
            'Trees & Binary Search Trees',
            'Graphs (BFS, DFS)',
            'Dynamic Programming',
            'Sorting & Searching Algorithms',
        ],
    },
    'OOP': {
        'course_name': 'OOP in Java — Udemy',
        'youtube_link': 'https://www.youtube.com/watch?v=bSrm9RXwBaI',
        'practice_platform': 'HackerRank OOP',
        'project_name': 'Library Management System',
        'estimated_duration': '3 weeks',
        'topics': [
            'Classes & Objects',
            'Encapsulation & Abstraction',
            'Inheritance & Polymorphism',
            'Interfaces & Abstract Classes',
            'Design Patterns (Singleton, Factory)',
        ],
    },
    'DBMS': {
        'course_name': 'Database Design — Coursera',
        'youtube_link': 'https://www.youtube.com/watch?v=HXV3zeQKqGY',
        'practice_platform': 'SQLZoo / W3Schools SQL',
        'project_name': 'E-Commerce Database Design',
        'estimated_duration': '4 weeks',
        'topics': [
            'ER Diagrams & Normalization',
            'SQL Queries (SELECT, JOIN, Subqueries)',
            'Indexing & Query Optimization',
            'Transactions & ACID Properties',
            'Stored Procedures & Triggers',
        ],
    },
    'Git': {
        'course_name': 'GitHub Foundations Certification',
        'youtube_link': 'https://www.youtube.com/watch?v=RGOj5yH7evk',
        'practice_platform': 'GitHub Skills',
        'project_name': 'Open Source Contribution',
        'estimated_duration': '2 weeks',
        'topics': [
            'Git Init, Add, Commit, Push',
            'Branching & Merging',
            'Pull Requests & Code Reviews',
            'Resolving Merge Conflicts',
            'Git Rebase & Cherry-pick',
        ],
    },
    # ── Full Stack Developer ──
    'HTML': {
        'course_name': 'freeCodeCamp HTML',
        'course_link': 'https://www.freecodecamp.org/learn/2022/responsive-web-design/',
        'youtube_link': 'https://www.youtube.com/watch?v=kUMe1FH4CHE',
        'practice_platform': 'W3Schools',
        'practice_link': 'https://www.w3schools.com/html/',
        'project_name': 'Portfolio Website',
        'project_description': 'Build a responsive portfolio using HTML and CSS.',
        'project_link': 'https://www.frontendmentor.io/challenges',
        'estimated_duration': '2 weeks',
        'topics': [
            'Introduction to HTML',
            'HTML Tags',
            'Forms',
            'Tables',
            'Semantic HTML',
        ],
    },
    'CSS': {
        'course_name': 'freeCodeCamp CSS',
        'course_link': 'https://www.freecodecamp.org/learn/',
        'youtube_link': 'https://www.youtube.com/watch?v=1Rs2ND1ryYc',
        'practice_platform': 'Frontend Mentor',
        'practice_link': 'https://www.frontendmentor.io/',
        'project_name': 'Landing Page',
        'project_description': 'Build a responsive landing page with modern CSS layouts.',
        'project_link': 'https://www.frontendmentor.io/challenges',
        'estimated_duration': '3 weeks',
        'topics': [
            'Selectors & Box Model',
            'Flexbox Layout',
            'CSS Grid Layout',
            'Responsive Design & Media Queries',
            'Animations & Transitions',
        ],
    },
    'JavaScript': {
        'course_name': 'JavaScript.info',
        'course_link': 'https://javascript.info/',
        'youtube_link': 'https://www.youtube.com/watch?v=PkZNo7MFNFg',
        'practice_platform': 'LeetCode',
        'practice_link': 'https://leetcode.com/',
        'project_name': 'To-Do App',
        'project_description': 'Build an interactive to-do app with DOM manipulation and local storage.',
        'project_link': 'https://www.frontendmentor.io/challenges',
        'estimated_duration': '4 weeks',
        'topics': [
            'Variables, Data Types & Operators',
            'Functions & Scope',
            'DOM Manipulation & Events',
            'Promises & Async/Await',
            'ES6+ Features (Arrow, Destructuring, Modules)',
            'Error Handling & Debugging',
        ],
    },
    'React': {
        'course_name': 'React — The Complete Guide (Udemy)',
        'youtube_link': 'https://www.youtube.com/watch?v=bMknfKXIFA8',
        'practice_platform': 'React.dev Tutorial',
        'project_name': 'E-Commerce Frontend',
        'estimated_duration': '6 weeks',
        'topics': [
            'Components & JSX',
            'Props & State Management',
            'Hooks (useState, useEffect, useContext)',
            'React Router',
            'API Integration (fetch/axios)',
            'Building & Deploying React Apps',
        ],
    },
    'Django': {
        'course_name': 'Django for Everybody — Coursera',
        'youtube_link': 'https://www.youtube.com/watch?v=F5mRW0jo-U4',
        'practice_platform': 'Django Project Tutorial (djangoproject.com)',
        'project_name': 'Full Stack Blog Application',
        'estimated_duration': '6 weeks',
        'topics': [
            'Django Project Setup & URLs',
            'Models & Migrations',
            'Views & Templates',
            'Forms & Authentication',
            'Django REST Framework Basics',
            'Deployment (Gunicorn + Nginx)',
        ],
    },
    # ── Cloud Engineer ──
    'Linux': {
        'course_name': 'Linux Foundation LFCS',
        'youtube_link': 'https://www.youtube.com/watch?v=sWbUDq4S6Y8',
        'practice_platform': 'OverTheWire Bandit',
        'project_name': 'Shell Scripting Automation',
        'estimated_duration': '4 weeks',
        'topics': [
            'Linux File System & Navigation',
            'File Permissions & Ownership',
            'Shell Scripting (Bash)',
            'Process Management',
            'Package Management (apt/yum)',
        ],
    },
    'AWS': {
        'course_name': 'AWS Solutions Architect Associate',
        'youtube_link': 'https://www.youtube.com/watch?v=Ia-UEYYR44s',
        'practice_platform': 'AWS Free Tier Labs',
        'project_name': 'Deploy 3-Tier Architecture on AWS',
        'estimated_duration': '8 weeks',
        'topics': [
            'IAM & Security Basics',
            'EC2, S3, & VPC',
            'RDS & DynamoDB',
            'Load Balancing & Auto Scaling',
            'CloudFormation & Infrastructure as Code',
            'Monitoring with CloudWatch',
        ],
    },
    'Docker': {
        'course_name': 'Docker Certified Associate',
        'youtube_link': 'https://www.youtube.com/watch?v=pTFZFxd4hOI',
        'practice_platform': 'Play with Docker',
        'project_name': 'Containerize Django Application',
        'estimated_duration': '3 weeks',
        'topics': [
            'Docker Images & Containers',
            'Dockerfile & Building Images',
            'Docker Compose',
            'Volumes & Networking',
            'Container Registry & Push/Pull',
        ],
    },
    'Kubernetes': {
        'course_name': 'CKA — Certified Kubernetes Admin',
        'youtube_link': 'https://www.youtube.com/watch?v=X48VuDVv0do',
        'practice_platform': 'Killercoda (Katacoda)',
        'project_name': 'K8s Cluster Deployment',
        'estimated_duration': '6 weeks',
        'topics': [
            'Pods, Deployments & Services',
            'ConfigMaps & Secrets',
            'Namespaces & RBAC',
            'Persistent Volumes',
            'Helm Charts',
            'Monitoring with Prometheus/Grafana',
        ],
    },
    # ── Cybersecurity Analyst ──
    'Networking': {
        'course_name': 'CompTIA Network+',
        'youtube_link': 'https://www.youtube.com/watch?v=qiQR5rTSshw',
        'practice_platform': 'Cisco Packet Tracer',
        'project_name': 'Network Topology Lab with Wireshark',
        'estimated_duration': '6 weeks',
        'topics': [
            'OSI & TCP/IP Models',
            'IP Addressing & Subnetting',
            'DNS, DHCP & HTTP',
            'Routing & Switching Basics',
            'Wireshark Packet Analysis',
        ],
    },
    'Ethical Hacking': {
        'course_name': 'CEH — Certified Ethical Hacker',
        'youtube_link': 'https://www.youtube.com/watch?v=3Kq1MIfTWCE',
        'practice_platform': 'TryHackMe / HackTheBox',
        'project_name': 'Penetration Test on DVWA',
        'estimated_duration': '8 weeks',
        'topics': [
            'Reconnaissance & Footprinting',
            'Scanning & Enumeration (Nmap)',
            'Vulnerability Assessment',
            'Exploitation Techniques',
            'Web Application Security (OWASP Top 10)',
            'Report Writing & Remediation',
        ],
    },
    'SIEM': {
        'course_name': 'Splunk Core Certified User',
        'youtube_link': 'https://www.youtube.com/watch?v=AoMNGpJkVIM',
        'practice_platform': 'Splunk Free / ELK Stack',
        'project_name': 'Log Analysis with Splunk/ELK',
        'estimated_duration': '4 weeks',
        'topics': [
            'SIEM Concepts & Architecture',
            'Log Collection & Parsing',
            'Search Queries (SPL / KQL)',
            'Alerts & Dashboards',
            'Incident Detection & Response',
        ],
    },
    'Cryptography': {
        'course_name': 'Cryptography I — Stanford (Coursera)',
        'youtube_link': 'https://www.youtube.com/watch?v=jhXCTbFnK8o',
        'practice_platform': 'CryptoHack',
        'project_name': 'Build a Secure Messaging App',
        'estimated_duration': '4 weeks',
        'topics': [
            'Symmetric Encryption (AES)',
            'Asymmetric Encryption (RSA)',
            'Hashing Algorithms (SHA, MD5)',
            'Digital Signatures & Certificates',
            'TLS/SSL Handshake',
        ],
    },
    # ── Generic "Certification" stage (used across careers) ──
    'Certification': {
        'course_name': 'Career-specific Certification Prep',
        'youtube_link': '',
        'practice_platform': 'Official Certification Portal',
        'project_name': 'Capstone Project + Exam Prep',
        'estimated_duration': '4–6 weeks',
        'topics': [
            'Review Core Concepts',
            'Practice Mock Exams',
            'Hands-on Lab / Capstone Project',
            'Schedule & Clear Certification Exam',
        ],
    },
}


# Default interactive links for skills not fully specified in RESOURCE_DATA
RESOURCE_LINK_DEFAULTS = {
    'Statistics': {
        'course_link': 'https://www.coursera.org/specializations/statistics',
        'practice_link': 'https://www.khanacademy.org/math/statistics-probability',
        'project_description': 'Perform descriptive statistics on a sales dataset.',
        'project_link': 'https://www.kaggle.com/datasets',
    },
    'Machine Learning': {
        'course_link': 'https://www.coursera.org/specializations/machine-learning-introduction',
        'practice_link': 'https://www.kaggle.com/learn',
        'project_description': 'Build a house price prediction model with scikit-learn.',
        'project_link': 'https://www.kaggle.com/competitions',
    },
    'Power BI': {
        'course_link': 'https://learn.microsoft.com/en-us/training/powerplatform/power-bi',
        'practice_link': 'https://learn.microsoft.com/en-us/power-bi/',
        'project_description': 'Create an interactive sales dashboard in Power BI.',
        'project_link': 'https://learn.microsoft.com/en-us/power-bi/create-reports/',
    },
    'Data Science Project': {
        'course_link': 'https://www.coursera.org/professional-certificates/ibm-data-science',
        'practice_link': 'https://www.kaggle.com/competitions',
        'project_description': 'Complete an end-to-end data science capstone project.',
        'project_link': 'https://www.kaggle.com/competitions',
    },
    'Deep Learning': {
        'course_link': 'https://www.coursera.org/specializations/deep-learning',
        'practice_link': 'https://course.fast.ai/',
        'project_description': 'Build an image classification model using CNNs.',
        'project_link': 'https://www.kaggle.com/competitions',
    },
    'TensorFlow': {
        'course_link': 'https://www.tensorflow.org/learn',
        'practice_link': 'https://playground.tensorflow.org/',
        'project_description': 'Deploy a TensorFlow model with TF Serving.',
        'project_link': 'https://www.tensorflow.org/tfx/guide/serving',
    },
    'NLP': {
        'course_link': 'https://huggingface.co/learn/nlp-course/chapter1/1',
        'practice_link': 'https://huggingface.co/models',
        'project_description': 'Build a sentiment analysis chatbot with transformers.',
        'project_link': 'https://huggingface.co/spaces',
    },
    'DSA': {
        'course_link': 'https://leetcode.com/explore/learn/',
        'practice_link': 'https://leetcode.com/',
        'project_description': 'Solve 100 LeetCode problems covering core data structures and algorithms.',
        'project_link': 'https://leetcode.com/problemset/',
    },
    'OOP': {
        'course_link': 'https://www.udemy.com/topic/object-oriented-programming/',
        'practice_link': 'https://www.hackerrank.com/domains/tutorials/10-days-of-javascript',
        'project_description': 'Build a library management system using OOP principles.',
        'project_link': 'https://github.com/topics/oop-project',
    },
    'DBMS': {
        'course_link': 'https://www.coursera.org/learn/database-design',
        'practice_link': 'https://sqlzoo.net/',
        'project_description': 'Design and implement an e-commerce database schema.',
        'project_link': 'https://github.com/topics/database-project',
    },
    'Git': {
        'course_link': 'https://skills.github.com/',
        'practice_link': 'https://github.com/skills',
        'project_description': 'Make an open source contribution using Git workflows.',
        'project_link': 'https://github.com/explore',
    },
    'React': {
        'course_link': 'https://react.dev/learn',
        'practice_link': 'https://react.dev/learn',
        'project_description': 'Build an e-commerce frontend with React components and routing.',
        'project_link': 'https://www.frontendmentor.io/challenges',
    },
    'Django': {
        'course_link': 'https://www.djangoproject.com/start/',
        'practice_link': 'https://docs.djangoproject.com/en/stable/intro/tutorial01/',
        'project_description': 'Build a full stack blog application with Django models and views.',
        'project_link': 'https://www.frontendmentor.io/challenges',
    },
    'Linux': {
        'course_link': 'https://training.linuxfoundation.org/training/introduction-to-linux/',
        'practice_link': 'https://overthewire.org/wargames/bandit/',
        'project_description': 'Write shell scripts to automate system administration tasks.',
        'project_link': 'https://github.com/topics/shell-script',
    },
    'AWS': {
        'course_link': 'https://aws.amazon.com/training/learn-about/cloud/',
        'practice_link': 'https://aws.amazon.com/free/',
        'project_description': 'Deploy a 3-tier architecture on AWS.',
        'project_link': 'https://aws.amazon.com/getting-started/hands-on/',
    },
    'Docker': {
        'course_link': 'https://docs.docker.com/get-started/',
        'practice_link': 'https://labs.play-with-docker.com/',
        'project_description': 'Containerize a Django application with Docker Compose.',
        'project_link': 'https://docs.docker.com/get-started/workshop/',
    },
    'Kubernetes': {
        'course_link': 'https://kubernetes.io/docs/tutorials/kubernetes-basics/',
        'practice_link': 'https://killercoda.com/',
        'project_description': 'Deploy and manage a Kubernetes cluster.',
        'project_link': 'https://kubernetes.io/docs/tutorials/',
    },
    'Networking': {
        'course_link': 'https://www.comptia.org/certifications/network',
        'practice_link': 'https://www.netacad.com/',
        'project_description': 'Set up a network topology lab and analyze packets with Wireshark.',
        'project_link': 'https://www.wireshark.org/docs/',
    },
    'Ethical Hacking': {
        'course_link': 'https://www.eccouncil.org/programs/certified-ethical-hacker-ceh/',
        'practice_link': 'https://tryhackme.com/',
        'project_description': 'Perform a penetration test on the DVWA vulnerable web app.',
        'project_link': 'https://github.com/digininja/DVWA',
    },
    'SIEM': {
        'course_link': 'https://www.splunk.com/en_us/training.html',
        'practice_link': 'https://www.elastic.co/training/',
        'project_description': 'Analyze security logs using Splunk or the ELK stack.',
        'project_link': 'https://www.splunk.com/en_us/download.html',
    },
    'Cryptography': {
        'course_link': 'https://www.coursera.org/learn/crypto',
        'practice_link': 'https://cryptohack.org/',
        'project_description': 'Build a secure messaging app using encryption.',
        'project_link': 'https://cryptohack.org/challenges/',
    },
    'Certification': {
        'course_link': 'https://www.coursera.org/',
        'practice_link': 'https://www.coursera.org/',
        'project_description': 'Complete a capstone project and prepare for your certification exam.',
        'project_link': 'https://www.coursera.org/',
    },
}


def _resource_defaults(skill_name, res):
    """Merge explicit resource data with link defaults."""
    link_data = RESOURCE_LINK_DEFAULTS.get(skill_name, {})
    course_link = res.get('course_link') or link_data.get('course_link', res.get('youtube_link', ''))
    practice_link = res.get('practice_link') or link_data.get('practice_link', '')
    project_description = res.get(
        'project_description',
        link_data.get('project_description', f'Complete the {res["project_name"]} project to apply your {skill_name} skills.'),
    )
    project_link = res.get('project_link') or link_data.get('project_link', course_link)
    return {
        'course_name': res['course_name'],
        'course_link': course_link,
        'youtube_link': res.get('youtube_link') or '',
        'practice_platform': res['practice_platform'],
        'practice_link': practice_link,
        'project_name': res['project_name'],
        'project_description': project_description,
        'project_link': project_link,
        'estimated_duration': res['estimated_duration'],
    }


class Command(BaseCommand):
    help = 'Seed career roles, skills, roadmap stages, learning resources, and topics'

    def handle(self, *args, **options):
        # ── 1. Seed Careers, Skills, Roadmap Stages ──
        for data in CAREER_DATA:
            career, created = CareerRole.objects.update_or_create(
                role_name=data['role_name'],
                defaults={'description': data['description']},
            )
            action = 'Created' if created else 'Updated'
            self.stdout.write(f'{action} career: {career.role_name}')

            CareerSkill.objects.filter(career_role=career).delete()
            for skill_name, priority in data['skills']:
                CareerSkill.objects.create(
                    career_role=career,
                    skill_name=skill_name,
                    priority_level=priority,
                )

            RoadmapStage.objects.filter(career_role=career).delete()
            for idx, stage in enumerate(data['roadmap'], start=1):
                RoadmapStage.objects.create(
                    career_role=career,
                    stage_number=idx,
                    skill=stage['skill'],
                    project=stage['project'],
                    certification=stage['certification'],
                    duration=stage['duration'],
                )

        # ── 2. Seed Learning Resources & Topics ──
        for skill_name, res in RESOURCE_DATA.items():
            LearningResource.objects.update_or_create(
                skill_name=skill_name,
                defaults=_resource_defaults(skill_name, res),
            )
            self.stdout.write(f'  Resource: {skill_name}')

            LearningTopic.objects.filter(skill_name__iexact=skill_name).delete()
            for order, topic_name in enumerate(res.get('topics', []), start=1):
                LearningTopic.objects.create(
                    skill_name=skill_name,
                    topic_name=topic_name,
                    display_order=order,
                )
            self.stdout.write(f'    → {len(res.get("topics", []))} topics seeded')

        self.stdout.write(self.style.SUCCESS('Successfully seeded all career data, resources, and topics!'))
