from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse, HttpResponseBadRequest
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from .models import Topic, Persona, DebateSession, DebateRound, DebateJudgement, DebateUpvote
from .ai_service import generate_speech, adjudicate_debate, detect_fallacies_in_text
from accounts.models import UserProfile

def home(request):
    """SaaS Landing Page: Hero, Feature showcase, Live Ticker, Featured Topics."""
    featured_topics = Topic.objects.filter(is_featured=True)[:6]
    personas = Persona.objects.all()[:6]
    recent_debates = DebateSession.objects.filter(status='COMPLETED').order_by('-created_at')[:4]
    
    total_debates = DebateSession.objects.count()
    completed_judgements = DebateJudgement.objects.count()

    context = {
        'featured_topics': featured_topics,
        'personas': personas,
        'recent_debates': recent_debates,
        'stats': {
            'total_debates': total_debates + 128, # Added base for social proof
            'completed_judgements': completed_judgements + 94,
            'personas_count': Persona.objects.count(),
        }
    }
    return render(request, 'debates/home.html', context)


def new_debate(request):
    """Debate Setup Wizard: Pick Topic, Mode, Persona, and Stance."""
    topics = Topic.objects.all()
    personas = Persona.objects.all()
    
    is_pro = False
    if request.user.is_authenticated:
        profile, _ = UserProfile.objects.get_or_create(user=request.user)
        is_pro = profile.is_pro
        if not profile.can_debate_today():
            messages.warning(request, "You have reached your free daily debate sparring limit (5/5). Upgrade to Pro for unlimited sparring!")
            return redirect('pricing')

    if request.method == 'POST':
        mode = request.POST.get('mode', 'USER_VS_AI')
        topic_id = request.POST.get('topic_id')
        custom_topic = request.POST.get('custom_topic', '').strip()
        user_stance = request.POST.get('user_stance', 'PRO')
        persona_1_id = request.POST.get('persona_1_id')
        persona_2_id = request.POST.get('persona_2_id')

        # Validation
        topic = None
        if topic_id and topic_id != 'custom':
            topic = get_object_or_404(Topic, id=topic_id)
        elif not custom_topic:
            messages.error(request, "Please select an existing topic or enter a custom proposition.")
            return redirect('new_debate')

        persona_1 = get_object_or_404(Persona, id=persona_1_id)
        persona_2 = None
        if mode == 'AI_VS_AI':
            if not persona_2_id or persona_1_id == persona_2_id:
                # pick a different second persona
                persona_2 = Persona.objects.exclude(id=persona_1.id).first()
            else:
                persona_2 = get_object_or_404(Persona, id=persona_2_id)

        session = DebateSession.objects.create(
            user=request.user if request.user.is_authenticated else None,
            topic=topic,
            custom_topic_text=custom_topic if not topic else '',
            mode=mode,
            user_stance=user_stance,
            persona_1=persona_1,
            persona_2=persona_2,
            current_round=1,
            status='ACTIVE'
        )

        if topic:
            topic.debates_count += 1
            topic.save(update_fields=['debates_count'])

        # If User vs AI and user is CON, the AI opens the debate first!
        if mode == 'USER_VS_AI' and user_stance == 'CON':
            ai_open = generate_speech(session, 1, persona_1, 'PRO', [])
            DebateRound.objects.create(
                session=session,
                round_number=1,
                speaker='AI_1',
                speaker_name=persona_1.name,
                stance='PRO',
                speech_title=f"Round 1 Opening: {persona_1.name}",
                content=ai_open['content'],
                detected_fallacies=ai_open.get('detected_fallacies', [])
            )

        if mode == 'AI_VS_AI':
            return redirect('spectator_colosseum', session_id=session.id)
        return redirect('arena', session_id=session.id)

    context = {
        'topics': topics,
        'personas': personas,
        'is_pro': is_pro,
    }
    return render(request, 'debates/new_debate.html', context)


def arena(request, session_id):
    """Interactive Sparring Ring for User vs AI."""
    session = get_object_or_404(DebateSession, id=session_id)
    session.views_count += 1
    session.save(update_fields=['views_count'])

    rounds = session.rounds.all().order_by('round_number', 'created_at')
    judgement = getattr(session, 'judgement', None)

    context = {
        'session': session,
        'rounds': rounds,
        'judgement': judgement,
        'user_stance_display': "Affirmative (PRO)" if session.user_stance == 'PRO' else "Negative (CON)",
        'ai_stance_display': "Negative (CON)" if session.user_stance == 'PRO' else "Affirmative (PRO)",
        'max_rounds': 4,
    }
    return render(request, 'debates/arena.html', context)


def submit_speech(request, session_id):
    """Handles submission of user speech, triggers AI counter-punch, and advances round."""
    session = get_object_or_404(DebateSession, id=session_id)
    if session.status == 'COMPLETED':
        return redirect('debate_detail', session_id=session.id)

    if request.method == 'POST':
        user_speech = request.POST.get('speech_content', '').strip()
        if not user_speech:
            messages.error(request, "Your speech argument cannot be blank.")
            return redirect('arena', session_id=session.id)

        current_r = session.current_round
        human_name = request.user.username if request.user.is_authenticated else "Human Contender"

        # 1. Detect fallacies in user speech
        user_fallacies = detect_fallacies_in_text(user_speech)

        # 2. Save user round
        DebateRound.objects.create(
            session=session,
            round_number=current_r,
            speaker='USER',
            speaker_name=human_name,
            stance=session.user_stance,
            speech_title=f"Round {current_r}: {human_name}",
            content=user_speech,
            detected_fallacies=user_fallacies
        )

        prior_rounds = list(session.rounds.all().order_by('round_number', 'created_at'))

        # 3. Generate AI counter-speech for this round
        ai_stance = 'CON' if session.user_stance == 'PRO' else 'PRO'
        ai_resp = generate_speech(
            session=session,
            round_number=current_r,
            speaker_persona=session.persona_1,
            stance=ai_stance,
            prior_rounds=prior_rounds,
            user_input=user_speech
        )

        DebateRound.objects.create(
            session=session,
            round_number=current_r,
            speaker='AI_1',
            speaker_name=session.persona_1.name,
            stance=ai_stance,
            speech_title=f"Round {current_r}: {session.persona_1.name}",
            content=ai_resp['content'],
            detected_fallacies=ai_resp.get('detected_fallacies', [])
        )

        # 4. Advance round or conclude debate
        if current_r >= 4:
            # All 4 rounds complete: Adjudicate!
            session.status = 'COMPLETED'
            session.current_round = 5
            
            # Run Chief Justice Adjudication
            judgement_data = adjudicate_debate(session)
            
            judgement = DebateJudgement.objects.create(
                session=session,
                verdict_title=judgement_data['verdict_title'],
                winner_name=judgement_data['winner_name'],
                summary_verdict=judgement_data['summary_verdict'],
                detailed_critique=judgement_data['detailed_critique'],
                speaker_1_name=judgement_data['speaker_1_name'],
                speaker_1_total_score=judgement_data['speaker_1_total_score'],
                speaker_1_metrics=judgement_data['speaker_1_metrics'],
                speaker_2_name=judgement_data['speaker_2_name'],
                speaker_2_total_score=judgement_data['speaker_2_total_score'],
                speaker_2_metrics=judgement_data['speaker_2_metrics'],
                key_takeaway=judgement_data.get('key_takeaway', ''),
                fallacy_audit=judgement_data.get('fallacy_audit', [])
            )

            session.winner = judgement_data['winner_code']
            session.save()

            # Record stats on user profile if logged in
            if request.user.is_authenticated:
                profile, _ = UserProfile.objects.get_or_create(user=request.user)
                outcome = 'WIN' if session.winner == 'USER' else ('LOSS' if session.winner == 'AI' else 'DRAW')
                profile.record_debate_completion(outcome)

            messages.success(request, f"The debate has concluded! Chief Justice declares {judgement_data['winner_name']} victorious.")
            return redirect('debate_detail', session_id=session.id)

        else:
            session.current_round = current_r + 1
            session.save()
            messages.success(request, f"Round {current_r} completed. Proceed to Round {session.current_round}!")
            return redirect('arena', session_id=session.id)

    return redirect('arena', session_id=session.id)


def spectator_colosseum(request, session_id):
    """Spectator Arena for watching two AI titans spar."""
    session = get_object_or_404(DebateSession, id=session_id)
    session.views_count += 1
    session.save(update_fields=['views_count'])

    rounds = session.rounds.all().order_by('round_number', 'created_at')
    judgement = getattr(session, 'judgement', None)

    context = {
        'session': session,
        'rounds': rounds,
        'judgement': judgement,
        'persona_1': session.persona_1,
        'persona_2': session.persona_2,
        'max_rounds': 4,
    }
    return render(request, 'debates/spectator.html', context)


def step_spectator_round(request, session_id):
    """Advances one round in AI vs AI Spectator Colosseum."""
    session = get_object_or_404(DebateSession, id=session_id)
    if session.status == 'COMPLETED':
        return redirect('debate_detail', session_id=session.id)

    current_r = session.current_round
    p1 = session.persona_1
    p2 = session.persona_2 or Persona.objects.exclude(id=p1.id).first()

    prior_rounds = list(session.rounds.all().order_by('round_number', 'created_at'))

    # P1 speaks (PRO)
    p1_speech = generate_speech(session, current_r, p1, 'PRO', prior_rounds)
    r1 = DebateRound.objects.create(
        session=session,
        round_number=current_r,
        speaker='AI_1',
        speaker_name=p1.name,
        stance='PRO',
        speech_title=f"Round {current_r}: {p1.name}",
        content=p1_speech['content'],
        detected_fallacies=p1_speech.get('detected_fallacies', [])
    )

    # P2 speaks (CON) with P1's newly generated argument in context
    prior_rounds.append(r1)
    p2_speech = generate_speech(session, current_r, p2, 'CON', prior_rounds)
    DebateRound.objects.create(
        session=session,
        round_number=current_r,
        speaker='AI_2',
        speaker_name=p2.name,
        stance='CON',
        speech_title=f"Round {current_r}: {p2.name}",
        content=p2_speech['content'],
        detected_fallacies=p2_speech.get('detected_fallacies', [])
    )

    if current_r >= 4:
        # Complete!
        session.status = 'COMPLETED'
        session.current_round = 5
        judgement_data = adjudicate_debate(session)
        
        DebateJudgement.objects.create(
            session=session,
            verdict_title=judgement_data['verdict_title'],
            winner_name=judgement_data['winner_name'],
            summary_verdict=judgement_data['summary_verdict'],
            detailed_critique=judgement_data['detailed_critique'],
            speaker_1_name=judgement_data['speaker_1_name'],
            speaker_1_total_score=judgement_data['speaker_1_total_score'],
            speaker_1_metrics=judgement_data['speaker_1_metrics'],
            speaker_2_name=judgement_data['speaker_2_name'],
            speaker_2_total_score=judgement_data['speaker_2_total_score'],
            speaker_2_metrics=judgement_data['speaker_2_metrics'],
            key_takeaway=judgement_data.get('key_takeaway', ''),
            fallacy_audit=judgement_data.get('fallacy_audit', [])
        )
        session.winner = judgement_data['winner_code']
        session.save()
        return redirect('debate_detail', session_id=session.id)
    else:
        session.current_round = current_r + 1
        session.save()
        return redirect('spectator_colosseum', session_id=session.id)


def debate_detail(request, session_id):
    """Comprehensive debate overview with radar scores, Chief Justice report, and transcript."""
    session = get_object_or_404(DebateSession, id=session_id)
    session.views_count += 1
    session.save(update_fields=['views_count'])

    rounds = session.rounds.all().order_by('round_number', 'created_at')
    judgement = getattr(session, 'judgement', None)

    # Check if session is upvoted by current visitor
    session_key = request.session.session_key
    has_upvoted = False
    if session_key:
        has_upvoted = DebateUpvote.objects.filter(session=session, session_key=session_key).exists()

    context = {
        'session': session,
        'rounds': rounds,
        'judgement': judgement,
        'has_upvoted': has_upvoted,
    }
    return render(request, 'debates/detail.html', context)


def community_arena(request):
    """Public showcase of community debates."""
    category = request.GET.get('category')
    search_q = request.GET.get('q', '').strip()
    mode = request.GET.get('mode')
    sort = request.GET.get('sort', 'recent')

    qs = DebateSession.objects.filter(is_public=True, status='COMPLETED')

    if category:
        qs = qs.filter(topic__category=category)
    if mode:
        qs = qs.filter(mode=mode)
    if search_q:
        qs = qs.filter(Q(custom_topic_text__icontains=search_q) | Q(topic__title__icontains=search_q))

    if sort == 'popular':
        qs = qs.order_by('-upvotes_count', '-views_count')
    else:
        qs = qs.order_by('-created_at')

    categories = [c[0] for c in Topic.CATEGORY_CHOICES]

    context = {
        'debates': qs[:24],
        'categories': categories,
        'selected_category': category,
        'selected_mode': mode,
        'selected_sort': sort,
        'search_q': search_q,
    }
    return render(request, 'debates/community.html', context)


def upvote_debate(request, session_id):
    """AJAX endpoint for upvoting debates."""
    if not request.session.session_key:
        request.session.save()
    session_key = request.session.session_key
    
    session = get_object_or_404(DebateSession, id=session_id)
    upvote, created = DebateUpvote.objects.get_or_create(
        session=session,
        session_key=session_key,
        defaults={'user': request.user if request.user.is_authenticated else None}
    )

    if created:
        session.upvotes_count += 1
        session.save(update_fields=['upvotes_count'])
        return JsonResponse({'status': 'upvoted', 'count': session.upvotes_count})
    else:
        upvote.delete()
        session.upvotes_count = max(0, session.upvotes_count - 1)
        session.save(update_fields=['upvotes_count'])
        return JsonResponse({'status': 'unvoted', 'count': session.upvotes_count})
