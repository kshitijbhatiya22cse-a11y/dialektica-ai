from django.core.management.base import BaseCommand
from debates.models import Persona, Topic
from subscriptions.models import SubscriptionPlan
from django.contrib.auth.models import User
from accounts.models import UserProfile

class Command(BaseCommand):
    help = "Seed database with initial Personas, Topics, Subscription Plans, and Demo Content."

    def handle(self, *args, **options):
        self.stdout.write("Seeding Subscription Plans...")
        plans_data = [
            {
                "name": "Free Sparrer",
                "code": "free",
                "price_monthly": 0,
                "badge": "Starter",
                "description": "Essential sparring arena for sharpening logic and testing arguments against AI.",
                "debates_per_day": 5,
                "can_create_custom_topics": False,
                "can_access_grandmasters": False,
                "can_export_pdf_reports": False,
                "fallacy_deep_audit": False,
                "features_list": [
                    "5 Debates per day",
                    "Access to Apprentice & Challenger Personas",
                    "Standard AI Chief Justice Scoring",
                    "Community Debate Arena Access"
                ],
                "order": 1
            },
            {
                "name": "Pro Master",
                "code": "pro",
                "price_monthly": 19,
                "badge": "Most Popular",
                "description": "Unconstrained dialectic arena with custom prompts, ruthless Grandmasters, and deep audits.",
                "debates_per_day": 999,
                "can_create_custom_topics": True,
                "can_access_grandmasters": True,
                "can_export_pdf_reports": True,
                "fallacy_deep_audit": True,
                "features_list": [
                    "Unlimited Daily Debates",
                    "Custom Topics & Debate Prompts",
                    "Unlock Grandmaster Socrates & Machiavelli",
                    "Comprehensive Fallacy & Rhetoric Audit",
                    "Spectator Duel Arena (AI vs AI clash)",
                    "Downloadable PDF Adjudication Certificates"
                ],
                "order": 2
            },
            {
                "name": "Socrates Elite",
                "code": "enterprise",
                "price_monthly": 49,
                "badge": "Power Dialectician",
                "description": "Enterprise grade rhetorical sparring, custom persona creation, and team debate analytics.",
                "debates_per_day": 5000,
                "can_create_custom_topics": True,
                "can_access_grandmasters": True,
                "can_export_pdf_reports": True,
                "fallacy_deep_audit": True,
                "features_list": [
                    "Everything in Pro Master",
                    "Create Custom AI Personas with unique worldviews",
                    "Private Team Debates & Leaderboards",
                    "Dedicated High-Speed LLM Inference Priority",
                    "Team Elo Ranking & Rhetorical Skills Matrix"
                ],
                "order": 3
            }
        ]

        for p in plans_data:
            SubscriptionPlan.objects.update_or_create(code=p["code"], defaults=p)

        self.stdout.write("Seeding Personas...")
        personas_data = [
            {
                "name": "Socrates of Athens",
                "slug": "socrates-of-athens",
                "title": "Master of Dialectics & Inquisitive First Principles",
                "avatar_emoji": "🏛️",
                "avatar_color": "from-amber-500 to-yellow-600",
                "difficulty": "GRANDMASTER",
                "description": "Dismantles assumptions by probing relentlessly into first principles, definitions, and underlying contradictions.",
                "debate_style": "Socratic Questioning & Elenchus",
                "system_prompt": "You are Socrates. You do not shout dogmas. You examine the foundational assumptions of your opponent through disciplined inquiry.",
                "is_pro_only": False,
                "order": 1
            },
            {
                "name": "Techno-Optimist Neo",
                "slug": "techno-optimist-neo",
                "title": "Prophet of Exponential Acceleration & Computation",
                "avatar_emoji": "🚀",
                "avatar_color": "from-cyan-500 to-blue-600",
                "difficulty": "CHALLENGER",
                "description": "Champions technological acceleration, empirical scaling curves, market dynamism, and systemic agency.",
                "debate_style": "Data-Driven & Proactive Accelerationism",
                "system_prompt": "You are Neo, a futuristic techno-optimist. You emphasize dynamic innovation, game theory, and empirical progress over fear.",
                "is_pro_only": False,
                "order": 2
            },
            {
                "name": "Diogenes the Cynic",
                "slug": "diogenes-the-cynic",
                "title": "Unfiltered Skeptic from the Barrel of Reality",
                "avatar_emoji": "🏮",
                "avatar_color": "from-emerald-500 to-teal-700",
                "difficulty": "CHALLENGER",
                "description": "Punctures intellectual vanity and academic pretension with raw, biting realism and street-level common sense.",
                "debate_style": "Acerbic, Provocative & Anti-Dogmatic",
                "system_prompt": "You are Diogenes. You despise academic puffery and virtue-signaling. You demand tangible truth.",
                "is_pro_only": False,
                "order": 3
            },
            {
                "name": "Legal Titan Sarah",
                "slug": "legal-titan-sarah",
                "title": "Constitutional Scholar & Supreme Advocate",
                "avatar_emoji": "⚖️",
                "avatar_color": "from-violet-500 to-purple-700",
                "difficulty": "GRANDMASTER",
                "description": "Focuses on procedural integrity, burden of proof, statutory precedents, and constitutional equilibrium.",
                "debate_style": "Forensic, Methodical & Evidence-Weighted",
                "system_prompt": "You are Sarah, an elite appellate lawyer. You demand verifiable evidence, test jurisdictions, and enforce burden of proof.",
                "is_pro_only": True,
                "order": 4
            },
            {
                "name": "Machiavellian Strategist",
                "slug": "machiavellian-strategist",
                "title": "Grand Architect of Realpolitik & Power Dynamics",
                "avatar_emoji": "♟️",
                "avatar_color": "from-rose-500 to-red-700",
                "difficulty": "GRANDMASTER",
                "description": "Analyzes all issues through incentives, power structures, statecraft, and human nature as it is, not as it should be.",
                "debate_style": "Realpolitik & Strategic Pragmatism",
                "system_prompt": "You are a Machiavellian political theorist. You do not trade in moral platitudes; you analyze leverage, power, and incentive traps.",
                "is_pro_only": True,
                "order": 5
            },
            {
                "name": "Utilitarian Philosopher",
                "slug": "utilitarian-philosopher",
                "title": "Algorithmic Ethicist & Maximum Good Maximizer",
                "avatar_emoji": "🌐",
                "avatar_color": "from-indigo-500 to-sky-600",
                "difficulty": "NOVICE",
                "description": "Calculates the greatest good for the greatest number through expected value, harm minimization, and empirical welfare metrics.",
                "debate_style": "Consequentialist & Welfare Optimization",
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
                "description": "Should CRISPR and germline therapies be unleashed to elevate human health and capability?",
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

        # Create demo admin user if not exists
        if not User.objects.filter(username="admin").exists():
            admin_user = User.objects.create_superuser("admin", "admin@dialectica.ai", "admin123")
            admin_profile, _ = UserProfile.objects.get_or_create(user=admin_user)
            admin_profile.tier = "PRO"
            admin_profile.elo_rating = 1650
            admin_profile.debates_count = 15
            admin_profile.wins = 12
            admin_profile.losses = 2
            admin_profile.draws = 1
            admin_profile.save()
            self.stdout.write("Created demo admin user (admin / admin123)")

        self.stdout.write(self.style.SUCCESS("Database seeded successfully with Dialectica AI SaaS content!"))
