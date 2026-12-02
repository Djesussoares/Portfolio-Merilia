
from django.contrib import admin
from .models import Profile, Education, Skill, Project, Experience, ContactMessage

admin.site.register(Profile)
admin.site.register(Education)
admin.site.register(Skill)
admin.site.register(Project)
admin.site.register(Experience)
admin.site.register(ContactMessage)

admin.site.site_header = "Administrasaun Portfóliu"
admin.site.site_title = "Portfóliu Pessoál"
admin.site.index_title = "Jere dadus website"
