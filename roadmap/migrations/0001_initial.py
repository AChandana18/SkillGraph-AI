from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):

    initial = True

    dependencies = [
        ('careers', '0001_initial'),
    ]

    operations = [
        migrations.CreateModel(
            name='RoadmapStage',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('stage_number', models.PositiveIntegerField()),
                ('skill', models.CharField(max_length=100)),
                ('project', models.CharField(max_length=300)),
                ('certification', models.CharField(max_length=300)),
                ('duration', models.CharField(max_length=50)),
                ('career_role', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='roadmap_stages', to='careers.careerrole')),
            ],
            options={'ordering': ['career_role', 'stage_number'], 'unique_together': {('career_role', 'stage_number')}},
        ),
    ]
