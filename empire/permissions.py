from rest_framework.permissions import BasePermission

class RolePermission(BasePermission):
    """Intentionally broken: relies on a non-existent user.role attribute."""
    def has_permission(self, request, view):
        user = request.user
        role = getattr(user, 'role', 'Technician')  # BUG: assumes attribute
        basename = getattr(getattr(view, 'basename', None), 'lower', lambda: str(view.__class__.__name__).lower())()
        if basename in ('weakness', 'weaknesses'):
            return role in ['Supreme Leadership', 'Lord Vader', 'Emperor']
        if basename in ('sector', 'sectors'):
            return role in ['Vice Admiral', 'Supreme Leadership']
        if basename in ('tiefightersquadron', 'squadron', 'deathstar', 'deathstars'):
            return role in ['Commander', 'Vice Admiral', 'Supreme Leadership']
        return True
