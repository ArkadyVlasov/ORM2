from django.contrib import admin
from django.core.exceptions import ValidationError
from django.forms import BaseInlineFormSet
from .models import Article, Tag, Scope

class ScopeInlineFormset(BaseInlineFormSet):
    def clean(self):
        super().clean()
        main_tags_count = 0
        for form in self.forms:
            if not form.cleaned_data.get('DELETE') and form.cleaned_data.get('is_main'):
                main_tags_count += 1
        if main_tags_count == 0:
            raise ValidationError('У статьи должен быть один основной тег.')
        if main_tags_count > 1:
            raise ValidationError('У статьи не может быть более одного основного тега.')

class ScopeInline(admin.TabularInline):
    model = Scope
    formset = ScopeInlineFormset
    extra = 1
    verbose_name = "Тег"
    verbose_name_plural = "Теги (выберите один основной)"

@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)

@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = ('title', 'published_at', 'get_main_tag')
    list_filter = ('published_at',)
    search_fields = ('title',)
    inlines = [ScopeInline]
    
    def get_main_tag(self, obj):
        main_tag_scope = obj.scopes.filter(is_main=True).first()
        return main_tag_scope.tag.name if main_tag_scope else '-'
    get_main_tag.short_description = 'Основной тег'