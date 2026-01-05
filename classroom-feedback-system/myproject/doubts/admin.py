from django.contrib import admin
from .models import Doubt, DoubtReply

class DoubtAdmin(admin.ModelAdmin):
    list_display = ('title', 'student', 'created_at', 'is_resolved')
    list_filter = ('is_resolved', 'created_at')
    search_fields = ('title', 'description', 'student__username')

class DoubtReplyAdmin(admin.ModelAdmin):
    list_display = ('doubt', 'teacher', 'created_at')

admin.site.register(Doubt, DoubtAdmin)
admin.site.register(DoubtReply, DoubtReplyAdmin)
