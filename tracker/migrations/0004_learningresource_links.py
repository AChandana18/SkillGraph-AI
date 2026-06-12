# Generated manually for Learning Tracker resource link enhancements

from django.db import migrations, models


RESOURCE_LINK_DATA = {
    'HTML': {
        'course_name': 'freeCodeCamp HTML',
        'course_link': 'https://www.freecodecamp.org/learn/2022/responsive-web-design/',
        'practice_platform': 'W3Schools',
        'practice_link': 'https://www.w3schools.com/html/',
        'project_name': 'Portfolio Website',
        'project_description': 'Build a responsive portfolio using HTML and CSS.',
        'project_link': 'https://www.frontendmentor.io/challenges',
    },
    'CSS': {
        'course_name': 'freeCodeCamp CSS',
        'course_link': 'https://www.freecodecamp.org/learn/',
        'practice_platform': 'Frontend Mentor',
        'practice_link': 'https://www.frontendmentor.io/',
        'project_name': 'Landing Page',
        'project_description': 'Build a responsive landing page with modern CSS layouts.',
        'project_link': 'https://www.frontendmentor.io/challenges',
    },
    'JavaScript': {
        'course_name': 'JavaScript.info',
        'course_link': 'https://javascript.info/',
        'practice_platform': 'LeetCode',
        'practice_link': 'https://leetcode.com/',
        'project_name': 'To-Do App',
        'project_description': 'Build an interactive to-do app with DOM manipulation and local storage.',
        'project_link': 'https://www.frontendmentor.io/challenges',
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


def seed_resource_links(apps, schema_editor):
    LearningResource = apps.get_model('tracker', 'LearningResource')
    for obj in LearningResource.objects.all():
        link_data = RESOURCE_LINK_DATA.get(obj.skill_name, {})
        for field, value in link_data.items():
            setattr(obj, field, value)
        if not obj.course_link and obj.youtube_link:
            obj.course_link = obj.youtube_link
        if not obj.project_description:
            obj.project_description = (
                f'Complete the {obj.project_name} project to apply your {obj.skill_name} skills.'
            )
        if not obj.project_link:
            obj.project_link = obj.course_link or obj.youtube_link or ''
        obj.save()


def reverse_seed(apps, schema_editor):
    LearningResource = apps.get_model('tracker', 'LearningResource')
    LearningResource.objects.all().update(
        course_link='',
        practice_link='',
        project_description='',
        project_link='',
    )


class Migration(migrations.Migration):

    dependencies = [
        ('tracker', '0003_learningtopic_and_topicprogress'),
    ]

    operations = [
        migrations.AddField(
            model_name='learningresource',
            name='course_link',
            field=models.URLField(blank=True, default='', max_length=500),
        ),
        migrations.AddField(
            model_name='learningresource',
            name='practice_link',
            field=models.URLField(blank=True, default='', max_length=500),
        ),
        migrations.AddField(
            model_name='learningresource',
            name='project_description',
            field=models.TextField(blank=True, default=''),
        ),
        migrations.AddField(
            model_name='learningresource',
            name='project_link',
            field=models.URLField(blank=True, default='', max_length=500),
        ),
        migrations.RunPython(seed_resource_links, reverse_seed),
    ]
