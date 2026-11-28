from django.contrib.auth.models import Group, Permission
from django.db.models.signals import post_migrate
from django.dispatch import receiver


@receiver(post_migrate)
def create_default_groups(sender, **kwargs):
    if sender.name != "groups":
        return

    member_group, _ = Group.objects.get_or_create(name="Участници")
    moderator_group, _ = Group.objects.get_or_create(name="Модератори")

    member_codenames = ["view_joboffer", "view_post", "add_post", "add_comment"]
    moderator_codenames = member_codenames + [
        "change_post",
        "delete_post",
        "change_comment",
        "delete_comment",
    ]

    permissions = Permission.objects.filter(
        content_type__app_label__in=["community", "jobs"],
    )
    member_group.permissions.add(*permissions.filter(codename__in=member_codenames))
    moderator_group.permissions.add(*permissions.filter(codename__in=moderator_codenames))
