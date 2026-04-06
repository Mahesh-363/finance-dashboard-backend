from rest_framework.permissions import BasePermission


class RoleBasedPermission(BasePermission):

    def has_permission(self, request, view):

        if request.user.role == 'admin':
            return True

        if request.user.role == 'analyst':
            return request.method in ['GET']

        if request.user.role == 'viewer':
            return request.method in ['GET']

        return False