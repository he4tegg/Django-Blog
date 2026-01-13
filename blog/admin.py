from django.contrib import admin
from .models import Post, Comment, Rating


class CommentInline(admin.TabularInline):
    """Inline admin for comments"""
    model = Comment
    extra = 0
    readonly_fields = ('author', 'created_at')
    fields = ('author', 'content', 'created_at')


class RatingInline(admin.TabularInline):
    """Inline admin for ratings"""
    model = Rating
    extra = 0
    readonly_fields = ('user', 'score', 'created_at')
    fields = ('user', 'score', 'created_at')


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    """Admin configuration for Post model"""
    list_display = ('title', 'author', 'created_at', 'updated_at', 'average_rating', 'comment_count')
    list_filter = ('created_at', 'updated_at', 'author')
    search_fields = ('title', 'content', 'author__username')
    prepopulated_fields = {'slug': ('title',)}
    date_hierarchy = 'created_at'
    ordering = ('-created_at',)
    readonly_fields = ('created_at', 'updated_at', 'slug')
    
    fieldsets = (
        ('Post Information', {
            'fields': ('title', 'slug', 'author', 'content')
        }),
        ('Metadata', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    inlines = [CommentInline, RatingInline]
    
    def comment_count(self, obj):
        """Display comment count"""
        return obj.comments.count()
    comment_count.short_description = 'Comments'
    
    def average_rating(self, obj):
        """Display average rating"""
        return f"{obj.average_rating()} ⭐"
    average_rating.short_description = 'Rating'


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    """Admin configuration for Comment model"""
    list_display = ('short_content', 'author', 'post', 'created_at')
    list_filter = ('created_at', 'author')
    search_fields = ('content', 'author__username', 'post__title')
    date_hierarchy = 'created_at'
    ordering = ('-created_at',)
    readonly_fields = ('created_at',)
    
    def short_content(self, obj):
        """Display shortened content"""
        return obj.content[:50] + '...' if len(obj.content) > 50 else obj.content
    short_content.short_description = 'Content'


@admin.register(Rating)
class RatingAdmin(admin.ModelAdmin):
    """Admin configuration for Rating model"""
    list_display = ('post', 'user', 'score', 'created_at')
    list_filter = ('score', 'created_at')
    search_fields = ('post__title', 'user__username')
    date_hierarchy = 'created_at'
    ordering = ('-created_at',)
    readonly_fields = ('created_at',)
