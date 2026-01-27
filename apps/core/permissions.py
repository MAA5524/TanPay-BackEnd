from rest_framework.permissions import BasePermission


class IsCompanyManager(BasePermission):
    def has_permission(self, request, view):
        return (
            request.user.is_authenticated
            and request.user.role == "company_manager"
        )
