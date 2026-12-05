import os
from django.core.management.base import BaseCommand
from debates.models import Persona, Topic
from django.contrib.auth.models import User
from accounts.models import UserProfile

class Command(BaseCommand):
    help = "Seed database with Personas, Topics, and Demo Content."

    def handle(self, *args, **options):
        self.stdout.write("Seeding Academic Personas...")
        personas_data = [
            {
                "name": "Socrates of Athens",
                "slug": "socrates-of-athens",
                "title": "Master of First-Principles Questioning",
                "avatar_emoji": "🏛️",
                "avatar_color": "bg-bronze-100 text-bronze-700 border-bronze-500/40",
                "difficulty": "GRANDMASTER",
                "description": "Examines assumptions by asking deep questions to uncover foundational truths and contradictions.",
                "debate_style": "Socratic Questioning & Core Logic",
                "system_prompt": "You are Socrates. You do not shout dogmas. You examine the foundational assumptions of your opponent through disciplined inquiry.",
                "is_pro_only": False,
                "order": 1
            },
            {
                "name": "Techno-Optimist Neo",
                "slug": "techno-optimist-neo",
                "title": "Futurist & Innovation Strategist",
                "avatar_emoji": "📜",
                "avatar_color": "bg-navy-100 text-navy-800 border-navy-700/30",
                "difficulty": "CHALLENGER",
                "description": "Champions rapid technological progress, empirical data, innovation, and long-term economic upside.",
                "debate_style": "Data-Driven & Future-Focused",
                "system_prompt": "You are Neo, a futuristic techno-optimist. You emphasize dynamic innovation, game theory, and empirical progress over fear.",
                "is_pro_only": False,
                "order": 2
            },
            {
                "name": "Diogenes the Cynic",
                "slug": "diogenes-the-cynic",
                "title": "Unfiltered Realist & Common-Sense Skeptic",
                "avatar_emoji": "🏮",
                "avatar_color": "bg-paper-300 text-ink-800 border-paper-400",
                "difficulty": "CHALLENGER",
                "description": "Cuts through academic jargon and intellectual vanity with raw realism, wit, and practical common sense.",
                "debate_style": "Direct, Provocative & Realistic",
                "system_prompt": "You are Diogenes. You despise academic puffery and virtue-signaling. You demand tangible truth.",
                "is_pro_only": False,
                "order": 3
            },
            {
                "name": "Legal Titan Sarah",
                "slug": "legal-titan-sarah",
                "title": "Appellate Advocate & Constitutional Scholar",
                "avatar_emoji": "⚖️",
                "avatar_color": "bg-claret-100 text-claret-800 border-claret-700/30",
                "difficulty": "GRANDMASTER",
                "description": "Focuses on rigorous evidence, burden of proof, legal precedents, and structural fairness.",
                "debate_style": "Evidence-Based & Methodical",
                "system_prompt": "You are Sarah, an elite appellate lawyer. You demand verifiable evidence, test jurisdictions, and enforce burden of proof.",
                "is_pro_only": False,
                "order": 4
            },
            {
                "name": "Machiavellian Strategist",
                "slug": "machiavellian-strategist",
                "title": "Realpolitik & Power Dynamics Analyst",
                "avatar_emoji": "♟️",
                "avatar_color": "bg-amber-100 text-amber-900 border-amber-600/30",
                "difficulty": "GRANDMASTER",
                "description": "Analyzes all issues through incentives, power structures, statecraft, and human nature as it actually is.",
                "debate_style": "Strategic Realism & Incentives",
                "system_prompt": "You are a Machiavellian political theorist. You do not trade in moral platitudes; you analyze leverage, power, and incentive traps.",
                "is_pro_only": False,
                "order": 5
            },
            {
                "name": "Utilitarian Philosopher",
                "slug": "utilitarian-philosopher",
                "title": "Consequentialist & Welfare Maximizer",
                "avatar_emoji": "🌐",
                "avatar_color": "bg-sage-100 text-sage-800 border-sage-700/30",
                "difficulty": "NOVICE",
                "description": "Measures policies by the greatest good for the greatest number, harm reduction, and measurable outcomes.",
                "debate_style": "Consequentialist & Outcome-Focused",
                "system_prompt": "You are a consequentialist utilitarian. You weigh decisions based on aggregate flourishing and systematic risk reduction.",
                "is_pro_only": False,
                "order": 6
            }
        ]

        for per in personas_data:
            Persona.objects.update_or_create(slug=per["slug"], defaults=per)

        self.stdout.write("Seeding Featured Topics...")
        topics_data = [
            {
                "title": "Artificial General Intelligence poses an existential threat to human civilization",
                "category": "AI & TECH",
                "description": "Examine alignment difficulties, recursive self-improvement speeds, control problems, and civilizational existential security.",
                "pro_seed": "Loss of human control over recursive superintelligence presents an irreversible catastrophic hazard.",
                "con_seed": "Superintelligence is an engineering discipline with manageable incremental safeguards and vast societal benefits.",
                "is_featured": True,
                "debates_count": 42
            },
            {
                "title": "Universal Basic Income is an imperative necessity for the post-automation economy",
                "category": "ECONOMICS",
                "description": "As automated cognitive agents replace labor markets, should income be uncoupled from traditional employment?",
                "pro_seed": "UBI provides an essential dignity floor and maintains consumer demand when labor markets dislocate.",
                "con_seed": "UBI drives inflationary pressures, disincentivizes productive innovation, and creates state dependence.",
                "is_featured": True,
                "debates_count": 31
            },
            {
                "title": "Human consciousness cannot be replicated or experienced by silicon architectures",
                "category": "PHILOSOPHY",
                "description": "Explore the hard problem of consciousness, functionalism, qualia, and the Chinese Room argument.",
                "pro_seed": "Substrate matters: biological neurochemistry generates subjective qualia that computational syntax cannot duplicate.",
                "con_seed": "Consciousness is an emergent computational pattern independent of carbon or silicon substrates.",
                "is_featured": True,
                "debates_count": 28
            },
            {
                "title": "Genetic editing of human embryos should be permitted to eliminate genetic disease and enhance cognition",
                "category": "ETHICS & SOCIETY",
                "description": "Should CRISPR and germline therapies be unleashed to eradicate hereditary afflictions?",
                "pro_seed": "We have a moral obligation to eradicate preventable hereditary afflictions and elevate human flourishing.",
                "con_seed": "Germline engineering risks severe eugenic stratification, irreversible genetic errors, and societal dystopia.",
                "is_featured": True,
                "debates_count": 19
            },
            {
                "title": "Direct democracy enabled by cryptographically verifiable voting should replace representative parliaments",
                "category": "ETHICS & SOCIETY",
                "description": "Can modern cryptographic identity tools render professional politicians obsolete through liquid citizen democracy?",
                "pro_seed": "Direct representation removes rent-seeking lobbyists and aligns policy directly with public will.",
                "con_seed": "Complex statecraft requires specialized deliberation to resist majoritarian tyranny and populist hysteria.",
                "is_featured": False,
                "debates_count": 14
            }
        ]

        for t in topics_data:
            Topic.objects.update_or_create(title=t["title"], defaults=t)

        admin_username = os.environ.get("DJANGO_SUPERUSER_USERNAME")
        admin_password = os.environ.get("DJANGO_SUPERUSER_PASSWORD")
        admin_email = os.environ.get("DJANGO_SUPERUSER_EMAIL", "admin@dialektica.ai")

        if admin_username and admin_password:
            if not User.objects.filter(username=admin_username).exists():
                admin_user = User.objects.create_superuser(admin_username, admin_email, admin_password)
                admin_profile, _ = UserProfile.objects.get_or_create(user=admin_user)
                admin_profile.elo_rating = 1650
                admin_profile.debates_count = 15
                admin_profile.wins = 12
                admin_profile.losses = 2
                admin_profile.draws = 1
                admin_profile.save()
                self.stdout.write(f"Created superuser '{admin_username}' from environment variables.")
        elif not User.objects.filter(is_superuser=True).exists():
            self.stdout.write(
                self.style.WARNING(
                    "No superuser exists yet. Run 'python manage.py createsuperuser' to create an admin account."
                )
            )

        self.stdout.write(self.style.SUCCESS("All personas and topics updated with classic academic styling!"))
