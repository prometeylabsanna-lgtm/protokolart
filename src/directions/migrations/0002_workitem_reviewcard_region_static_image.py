import django.db.models.deletion
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('geo', '0001_initial'),
        ('directions', '0001_initial'),
    ]

    operations = [
        migrations.AddField(
            model_name='reviewcard',
            name='region',
            field=models.ForeignKey(
                blank=True,
                null=True,
                on_delete=django.db.models.deletion.CASCADE,
                related_name='reviews',
                to='geo.region',
                verbose_name='Регіон',
            ),
        ),
        migrations.AddField(
            model_name='reviewcard',
            name='static_image',
            field=models.CharField(
                blank=True,
                help_text='Шлях від static/, напр. images/protocol-works/work-1.jpg',
                max_length=255,
            ),
        ),
        migrations.AddField(
            model_name='workitem',
            name='region',
            field=models.ForeignKey(
                blank=True,
                null=True,
                on_delete=django.db.models.deletion.CASCADE,
                related_name='works',
                to='geo.region',
                verbose_name='Регіон',
            ),
        ),
        migrations.AddField(
            model_name='workitem',
            name='static_image',
            field=models.CharField(
                blank=True,
                help_text='Шлях від static/, напр. images/protocol-works/work-1.jpg',
                max_length=255,
            ),
        ),
    ]
