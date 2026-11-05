from django.test import TestCase, Client
from django.urls import reverse
from django.contrib.auth.models import User
from .models import Persona, Topic, DebateSession, DebateRound, DebateJudgement
from .ai_service import detect_fallacies_in_text, generate_speech, adjudicate_debate

class DialecticaEngineTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="testphilosopher", password="testpassword123")
        self.persona = Persona.objects.create(
            name="Socrates",
            title="Master of Inquiry",
            avatar_emoji="🏛️",
            difficulty="CHALLENGER",
            description="Probing debater",
            debate_style="Socratic"
        )
        self.topic = Topic.objects.create(
            title="Silicon Consciousness Dilemma",
            category="PHILOSOPHY",
            description="Can machines think?"
        )
        self.session = DebateSession.objects.create(
            user=self.user,
            topic=self.topic,
            mode='USER_VS_AI',
            user_stance='PRO',
            persona_1=self.persona
        )

    def test_fallacy_detection(self):
        fallacious_text = "Either we ban all AI research right now or civilization is doomed forever!"
        fallacies = detect_fallacies_in_text(fallacious_text)
        self.assertTrue(len(fallacies) > 0)
        self.assertEqual(fallacies[0]['name'], "False Dichotomy")

    def test_speech_generation(self):
        speech = generate_speech(self.session, 1, self.persona, 'CON', [])
        self.assertIn("content", speech)
        self.assertTrue(len(speech['content']) > 50)

    def test_adjudication_engine(self):
        # Create 4 rounds
        for r in range(1, 5):
            DebateRound.objects.create(
                session=self.session,
                round_number=r,
                speaker='USER',
                speaker_name='testphilosopher',
                stance='PRO',
                content='Argument for the affirmative stance.'
            )
            DebateRound.objects.create(
                session=self.session,
                round_number=r,
                speaker='AI_1',
                speaker_name='Socrates',
                stance='CON',
                content='Socratic counter-inquiry dismantles the affirmative.'
            )

        judgement = adjudicate_debate(self.session)
        self.assertIn('winner_name', judgement)
        self.assertIn('speaker_1_total_score', judgement)
        self.assertIn('speaker_2_total_score', judgement)
        self.assertTrue(0 <= judgement['speaker_1_total_score'] <= 100)

    def test_views_response(self):
        client = Client()
        
        # Test Home
        resp = client.get(reverse('home'))
        self.assertEqual(resp.status_code, 200)

        # Test Community
        resp = client.get(reverse('community_arena'))
        self.assertEqual(resp.status_code, 200)

        # Test New Debate
        resp = client.get(reverse('new_debate'))
        self.assertEqual(resp.status_code, 200)

        # Test Arena
        resp = client.get(reverse('arena', args=[self.session.id]))
        self.assertEqual(resp.status_code, 200)

        # Test Pricing
        resp = client.get(reverse('pricing'))
        self.assertEqual(resp.status_code, 200)
