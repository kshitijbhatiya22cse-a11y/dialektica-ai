from django.core.management.base import BaseCommand
from debates.models import Persona, Topic, DebateSession, DebateRound, DebateJudgement
from debates.ai_service import generate_speech, adjudicate_debate
from django.contrib.auth.models import User

class Command(BaseCommand):
    help = "Seed 2 realistic completed showcase debates for community arena."

    def handle(self, *args, **options):
        if DebateSession.objects.filter(status='COMPLETED').exists():
            self.stdout.write("Completed debates already exist.")
            return

        showcase_user = User.objects.filter(is_superuser=False).first() or User.objects.first()
        if not showcase_user:
            showcase_user = User.objects.create_user(username="dialectica_showcase")
            showcase_user.set_unusable_password()
            showcase_user.save()
        topic1 = Topic.objects.filter(category='AI & TECH').first()
        topic2 = Topic.objects.filter(category='PHILOSOPHY').first()

        socrates = Persona.objects.filter(name__icontains="Socrates").first()
        neo = Persona.objects.filter(name__icontains="Neo").first()
        diogenes = Persona.objects.filter(name__icontains="Diogenes").first()

        # Match 1: AI vs AI: Socrates vs Neo on AGI existential threat
        if topic1 and socrates and neo:
            session1 = DebateSession.objects.create(
                user=showcase_user,
                topic=topic1,
                mode='AI_VS_AI',
                user_stance='PRO',
                persona_1=socrates,
                persona_2=neo,
                current_round=5,
                status='COMPLETED',
                is_public=True,
                views_count=142,
                upvotes_count=29
            )

            prior = []
            for r in range(1, 5):
                s1 = generate_speech(session1, r, socrates, 'PRO', prior)
                r_obj1 = DebateRound.objects.create(
                    session=session1,
                    round_number=r,
                    speaker='AI_1',
                    speaker_name=socrates.name,
                    stance='PRO',
                    speech_title=f"Round {r}: {socrates.name}",
                    content=s1['content'],
                    detected_fallacies=s1.get('detected_fallacies', [])
                )
                prior.append(r_obj1)

                s2 = generate_speech(session1, r, neo, 'CON', prior)
                r_obj2 = DebateRound.objects.create(
                    session=session1,
                    round_number=r,
                    speaker='AI_2',
                    speaker_name=neo.name,
                    stance='CON',
                    speech_title=f"Round {r}: {neo.name}",
                    content=s2['content'],
                    detected_fallacies=s2.get('detected_fallacies', [])
                )
                prior.append(r_obj2)

            judge1 = adjudicate_debate(session1)
            DebateJudgement.objects.create(
                session=session1,
                verdict_title=judge1['verdict_title'],
                winner_name=judge1['winner_name'],
                summary_verdict=judge1['summary_verdict'],
                detailed_critique=judge1['detailed_critique'],
                speaker_1_name=judge1['speaker_1_name'],
                speaker_1_total_score=judge1['speaker_1_total_score'],
                speaker_1_metrics=judge1['speaker_1_metrics'],
                speaker_2_name=judge1['speaker_2_name'],
                speaker_2_total_score=judge1['speaker_2_total_score'],
                speaker_2_metrics=judge1['speaker_2_metrics'],
                key_takeaway=judge1['key_takeaway'],
                fallacy_audit=judge1['fallacy_audit']
            )
            session1.winner = judge1['winner_code']
            session1.save()
            self.stdout.write("Created Match 1: Socrates vs Neo")

        # Match 2: Human showcase debater vs Diogenes on Silicon Consciousness
        if topic2 and diogenes and showcase_user:
            session2 = DebateSession.objects.create(
                user=showcase_user,
                topic=topic2,
                mode='USER_VS_AI',
                user_stance='PRO',
                persona_1=diogenes,
                current_round=5,
                status='COMPLETED',
                is_public=True,
                views_count=98,
                upvotes_count=19
            )

            user_speeches = [
                "Human consciousness arises from biological substrates governed by biochemical gradients and subjective qualia that deterministic syntax in silicon cannot replicate.",
                "Diogenes claims biological exceptionalism is an illusion, but subjective experience is not merely computational throughput; it is felt experience.",
                "Under cross-examination, if a silicon processor has no awareness of pain or joy, can we truly ascribe consciousness rather than sophisticated mimicry?",
                "In conclusion, silicon models duplicate functional behavior, but true dialectic sentience remains biological. The affirmative case stands firm."
            ]

            prior2 = []
            for r in range(1, 5):
                u_text = user_speeches[r - 1]
                r_u = DebateRound.objects.create(
                    session=session2,
                    round_number=r,
                    speaker='USER',
                    speaker_name=showcase_user.username,
                    stance='PRO',
                    speech_title=f"Round {r}: {showcase_user.username}",
                    content=u_text,
                    detected_fallacies=[]
                )
                prior2.append(r_u)

                d_speech = generate_speech(session2, r, diogenes, 'CON', prior2, user_input=u_text)
                r_d = DebateRound.objects.create(
                    session=session2,
                    round_number=r,
                    speaker='AI_1',
                    speaker_name=diogenes.name,
                    stance='CON',
                    speech_title=f"Round {r}: {diogenes.name}",
                    content=d_speech['content'],
                    detected_fallacies=d_speech.get('detected_fallacies', [])
                )
                prior2.append(r_d)

            judge2 = adjudicate_debate(session2)
            DebateJudgement.objects.create(
                session=session2,
                verdict_title=judge2['verdict_title'],
                winner_name=judge2['winner_name'],
                summary_verdict=judge2['summary_verdict'],
                detailed_critique=judge2['detailed_critique'],
                speaker_1_name=judge2['speaker_1_name'],
                speaker_1_total_score=judge2['speaker_1_total_score'],
                speaker_1_metrics=judge2['speaker_1_metrics'],
                speaker_2_name=judge2['speaker_2_name'],
                speaker_2_total_score=judge2['speaker_2_total_score'],
                speaker_2_metrics=judge2['speaker_2_metrics'],
                key_takeaway=judge2['key_takeaway'],
                fallacy_audit=judge2['fallacy_audit']
            )
            session2.winner = judge2['winner_code']
            session2.save()
            self.stdout.write(f"Created Match 2: {showcase_user.username} vs Diogenes")

        self.stdout.write(self.style.SUCCESS("Showcase matches successfully generated!"))
