from django.contrib import admin
from .models import Movie, Review, Report

class MovieAdmin(admin.ModelAdmin):
    ordering = ['name']
    search_fields = ['name']
admin.site.register(Movie, MovieAdmin)
admin.site.register(Review)

@admin.register(Report)
class ReportAdmin(admin.ModelAdmin):
    list_display = ["review", "reported_user", "reported_by", "date"]
    list_filter = ["date"]
    readonly_fields = ["review", "reported_user", "reported_by", "date"]
    def has_add_permission(self, request):
        False