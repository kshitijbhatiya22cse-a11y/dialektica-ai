from django.db import models
from django.contrib.auth.models import User
from django.utils.text import slugify

class Persona(models.Model):
    DIFFICULTY_CHOICES = [
        ('NOVICE', 'Apprentice Debater (Forgiving)'),
        ('CHALLENGER', 'Dialectic Sparrer (Rigorous)'),
        ('GRANDMASTER', 'Grandmaster Philosopher (Ruthless)'),
    ]

    name = models.CharField(max_length=100)
    slug = models.SlugField(max_length=120, unique=True, blank=True)
    title = models.CharField(max_length=150)
    avatar_emoji = models.CharField(max_length=10, default="🏛️")
    avatar_color = models.CharField(max_length=30, default="from-violet-600 to-indigo-600")
    difficulty = models.CharField(max_length=20, choices=DIFFICULTY_CHOICES, default='CHALLENGER')
    description = models.TextField()
    debate_style = models.CharField(max_length=100, default="Socratic & Empirical")
    system_prompt = models.TextField(help_text="Guidance for this persona's worldview and argumentation style.")
    is_pro_only = models.BooleanField(default=False)
    order = models.IntegerField(default=0)

    class Meta:
        ordering = ['order', 'name']

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.avatar_emoji} {self.name} - {self.title}"


class Topic(models.Model):
    CATEGORY_CHOICES = [
        ('AI & TECH', 'Artificial Intelligence & Tech'),
        ('PHILOSOPHY', 'Philosophy & Consciousness'),
        ('ETHICS & SOCIETY', 'Ethics, Law & Society'),
        ('ECONOMICS', 'Future Economics & Work'),
        ('SCIENCE & COSMOS', 'Science, Space & Futurism'),
    ]

    title = models.CharField(max_length=255)
    slug = models.SlugField(max_length=280, unique=True, blank=True)
    category = models.CharField(max_length=30, choices=CATEGORY_CHOICES, default='AI & TECH')
    description = models.TextField()
    pro_seed = models.CharField(max_length=255, default="In favor of this proposition.")
    con_seed = models.CharField(max_length=255, default="Opposed to this proposition.")
    is_featured = models.BooleanField(default=True)
    debates_count = models.IntegerField(default=0)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)[:250]
        super().save(*args, **kwargs)

    def __str__(self):
        return f"[{self.category}] {self.title}"


class DebateSession(models.Model):
    MODE_CHOICES = [
        ('USER_VS_AI', 'Sparring: User vs AI'),
        ('AI_VS_AI', 'Colosseum: AI vs AI Spectator Duel'),
    ]

    STANCE_CHOICES = [
        ('PRO', 'Affirmative (PRO)'),
        ('CON', 'Negative (CON)'),
    ]

    STATUS_CHOICES = [
        ('ACTIVE', 'Active in Progress'),
        ('COMPLETED', 'Debate Concluded & Judged'),
    ]

    WINNER_CHOICES = [
        ('PENDING', 'Pending Judgement'),
        ('USER', 'User Victory'),
        ('AI', 'AI Victory'),
        ('PERSONA_1', 'Persona 1 Victory'),
        ('PERSONA_2', 'Persona 2 Victory'),
        ('DRAW', 'Stalemate / Draw'),
    ]

    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='debates')
    topic = models.ForeignKey(Topic, on_delete=models.SET_NULL, null=True, blank=True, related_name='debates')
    custom_topic_text = models.CharField(max_length=300, blank=True)
    
    mode = models.CharField(max_length=20, choices=MODE_CHOICES, default='USER_VS_AI')
    user_stance = models.CharField(max_length=10, choices=STANCE_CHOICES, default='PRO')
    
    persona_1 = models.ForeignKey(Persona, on_delete=models.CASCADE, related_name='debates_p1')
    persona_2 = models.ForeignKey(Persona, on_delete=models.SET_NULL, null=True, blank=True, related_name='debates_p2')
    
    current_round = models.IntegerField(default=1) # 1: Opening, 2: Rebuttal, 3: Cross-Exam, 4: Closing, 5: Judged
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='ACTIVE')
    winner = models.CharField(max_length=20, choices=WINNER_CHOICES, default='PENDING')
    
    is_public = models.BooleanField(default=True)
    upvotes_count = models.IntegerField(default=0)
    views_count = models.IntegerField(default=0)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    @property
    def display_topic(self):
        if self.topic:
            return self.topic.title
        return self.custom_topic_text or "Untitled Dialectic Inquiry"

    @property
    def ai_opponent_stance(self):
        return 'CON' if self.user_stance == 'PRO' else 'PRO'

    @property
    def round_name(self):
        names = {
            1: "Round 1: Opening Arguments",
            2: "Round 2: Rebuttal & Critique",
            3: "Round 3: Cross-Examination",
            4: "Round 4: Closing Statements",
            5: "Final: Chief Justice Adjudication"
        }
        return names.get(self.current_round, f"Round {self.current_round}")

    def __str__(self):
        return f"{self.display_topic} ({self.mode})"


class DebateRound(models.Model):
    SPEAKER_CHOICES = [
        ('USER', 'User (Human)'),
        ('AI_1', 'AI Persona 1'),
        ('AI_2', 'AI Persona 2'),
    ]

    session = models.ForeignKey(DebateSession, on_delete=models.CASCADE, related_name='rounds')
    round_number = models.IntegerField() # 1 to 4
    speaker = models.CharField(max_length=10, choices=SPEAKER_CHOICES)
    speaker_name = models.CharField(max_length=100)
    stance = models.CharField(max_length=10, choices=[('PRO', 'PRO'), ('CON', 'CON')])
    speech_title = models.CharField(max_length=150, blank=True)
    content = models.TextField()
    
    # Detected fallacies stored as a JSON list of objects:
    # [{"name": "Strawman", "explanation": "..."}, {"name": "Ad Hominem", "explanation": "..."}]
    detected_fallacies = models.JSONField(default=list, blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['round_number', 'created_at']

    def __str__(self):
        return f"Round {self.round_number} - {self.speaker_name}"


class DebateJudgement(models.Model):
    session = models.OneToOneField(DebateSession, on_delete=models.CASCADE, related_name='judgement')
    verdict_title = models.CharField(max_length=200, default="The Verdict of Dialectical Reason")
    winner_name = models.CharField(max_length=100)
    summary_verdict = models.TextField()
    detailed_critique = models.TextField()

    # Scores (0 to 100)
    speaker_1_name = models.CharField(max_length=100)
    speaker_1_total_score = models.IntegerField(default=75)
    speaker_1_metrics = models.JSONField(default=dict)
    # e.g.: {"logic": 85, "persuasion": 80, "fallacy_resistance": 90, "rhetoric": 75, "rebuttal": 85}

    speaker_2_name = models.CharField(max_length=100)
    speaker_2_total_score = models.IntegerField(default=75)
    speaker_2_metrics = models.JSONField(default=dict)

    key_takeaway = models.TextField(blank=True)
    fallacy_audit = models.JSONField(default=list, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Judgement: {self.session.display_topic} -> Winner: {self.winner_name}"


class DebateUpvote(models.Model):
    session = models.ForeignKey(DebateSession, on_delete=models.CASCADE, related_name='upvotes')
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    session_key = models.CharField(max_length=100, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('session', 'session_key')
