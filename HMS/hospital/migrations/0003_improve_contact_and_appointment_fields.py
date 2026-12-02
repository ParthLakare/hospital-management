from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('hospital', '0002_alter_doctormodel_spec'),
    ]

    operations = [
        migrations.AlterField(
            model_name='doctormodel',
            name='contact',
            field=models.CharField(max_length=20),
        ),
        migrations.AlterField(
            model_name='patientmodel',
            name='contact',
            field=models.CharField(max_length=20),
        ),
        migrations.AlterField(
            model_name='patientmodel',
            name='cause',
            field=models.CharField(max_length=100),
        ),
        migrations.AlterField(
            model_name='appointmentmodel',
            name='status',
            field=models.CharField(
                choices=[('Pending', 'Pending'), ('Completed', 'Completed'), ('Cancelled', 'Cancelled')],
                default='Pending',
                max_length=20,
            ),
        ),
    ]
