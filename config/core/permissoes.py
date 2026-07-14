from django.contrib.auth.decorators import user_passes_test


def secretaria_ou_profissional(user):
    return (
        user.is_authenticated and
        (
            user.groups.filter(name="Secretaria").exists()
            or
            user.groups.filter(name="Profissional_Saude").exists()
        )
    )


def profissional(user):
    return (
        user.is_authenticated and
        user.groups.filter(name="Profissional_Saude").exists()
    )