import django.core.validators
from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = [
    ]

    operations = [
        migrations.CreateModel(
            name='JobOffer',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('title', models.CharField(max_length=120)),
                ('employer', models.CharField(max_length=120)),
                ('category', models.CharField(choices=[('restaurant', 'Restaurant'), ('hotel', 'Hotel'), ('retail', 'Retail'), ('outdoors', 'Outdoors'), ('other', 'Other')], max_length=20)),
                ('city', models.CharField(max_length=100)),
                ('state', models.CharField(max_length=80)),
                ('hourly_pay', models.DecimalField(decimal_places=2, max_digits=6, validators=[django.core.validators.MinValueValidator(1)])),
                ('description', models.TextField()),
                ('housing_available', models.BooleanField(default=False)),
                ('housing_weekly_cost', models.DecimalField(blank=True, decimal_places=2, max_digits=6, null=True, validators=[django.core.validators.MinValueValidator(0)])),
                ('start_date', models.DateField(blank=True, null=True)),
                ('end_date', models.DateField(blank=True, null=True)),
                ('is_active', models.BooleanField(default=True)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
            ],
            options={
                'ordering': ['state', 'city', 'title'],
            },
        ),
    ]
