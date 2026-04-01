from django.shortcuts import render, redirect
from .models import Flashcard
import random

def home(request):
    return render(request, 'core/home.html')

def add_question(request):
    if request.method == 'POST':
        # get data in html
        sub = request.POST.get('subject')
        q_text = request.POST.get('question')
        correct = request.POST.get('correct_answer')
        incorrect = request.POST.get('incorrect_answer')

        # save the data
        Flashcard.objects.create(
            subject=sub, question=q_text, 
            correct_answer=correct, incorrect_answer=incorrect
        )
        return redirect('question_list')

    return render(request, 'core/add_question.html')

def question_list(request):
    cards = Flashcard.objects.all()
    return render(request, 'core/question_list.html', {'cards': cards})

def delete_question(request, card_id):
    card = Flashcard.objects.get(id=card_id)
    card.delete()
    return redirect('question_list')

def select_subject(request):
    if request.method == 'POST':
        chosen_subject = request.POST.get('subject')
        return redirect('quiz', subject=chosen_subject)
    return render(request, 'core/select_subject.html')

def quiz(request, subject):
    # get cards for subject
    cards = list(Flashcard.objects.filter(subject=subject))
    
    if not cards:
        return render(request, 'core/home.html', {'message': 'No questions found for this subject!'})

    # pick random card
    card = random.choice(cards)
    
    # put answers in list and shuffle
    answers = [card.correct_answer, card.incorrect_answer]
    random.shuffle(answers)

    context = {
        'card': card,
        'answers': answers,
        'subject': subject
    }
    return render(request, 'core/core.html', context)
