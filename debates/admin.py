from django.contrib import admin
from .models import Persona, Topic, DebateSession, DebateRound, DebateJudgement, DebateUpvote

@admin.register(Persona)
class PersonaAdmin(admin.ModelAdmin):
    list_display = ('avatar_emoji', 'name', 'difficulty', 'debate_style', 'is_pro_only', 'order')
    list_filter = ('difficulty', 'is_pro_only')
    search_fields = ('name', 'title', 'description')
    prepopulated_fields = {'slug': ('name',)}

@admin.register(Topic)
class TopicAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'is_featured', 'debates_count')
    list_filter = ('category', 'is_featured')
    search_fields = ('title', 'description')

class DebateRoundInline(admin.TabularInline):
    model = DebateRound
    extra = 0
    readonly_fields = ('round_number', 'speaker', 'speaker_name', 'stance', 'created_at')

class DebateJudgementInline(admin.StackedInline):
    model = DebateJudgement
    extra = 0
    readonly_fields = ('winner_name', 'speaker_1_total_score', 'speaker_2_total_score', 'summary_verdict')

@admin.register(DebateSession)
class DebateSessionAdmin(admin.ModelAdmin):
    list_display = ('id', 'display_topic', 'mode', 'status', 'winner', 'current_round', 'user', 'created_at')
    list_filter = ('mode', 'status', 'winner', 'created_at')
    search_fields = ('custom_topic_text', 'user__username', 'topic__title')
    inlines = [DebateRoundInline, DebateJudgementInline]

@admin.register(DebateJudgement)
class DebateJudgementAdmin(admin.ModelAdmin):
    list_display = ('session', 'winner_name', 'speaker_1_total_score', 'speaker_2_total_score', 'created_at')

@admin.register(DebateUpvote)
class DebateUpvoteAdmin(admin.ModelAdmin):
    list_display = ('session', 'user', 'created_at')
