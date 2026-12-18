from django.conf import settings
from django.db import migrations, models


def set_owner(apps, schema_editor):
    alias = schema_editor.connection.alias
    rows = apps.get_model('learning_logs', 'Topic').objects.using(alias).filter(owner=None)
    if not rows.exists():
        return
    users = apps.get_model('auth', 'User').objects.using(alias)
    user = users.order_by('-is_superuser', 'pk').first()
    if user is None:
        raise RuntimeError('Сначала создайте пользователя для существующих записей')
    rows.update(owner_id=user.pk)


class Migration(migrations.Migration):
    dependencies = [
        ('learning_logs', '0001_initial'),
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]
    operations = [
        migrations.AddField(
            model_name='topic', name='owner',
            field=models.ForeignKey(to=settings.AUTH_USER_MODEL, on_delete=models.CASCADE, null=True),
        ),
        migrations.RunPython(set_owner, migrations.RunPython.noop),
        migrations.AlterField(
            model_name='topic', name='owner',
            field=models.ForeignKey(to=settings.AUTH_USER_MODEL, on_delete=models.CASCADE),
        ),
    ]

