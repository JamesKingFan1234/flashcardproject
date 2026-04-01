from django.db import models

class Flashcard(models.Model):
    SUBJECT_CHOICES = [
        ('Maths', 'Maths'),
        ('English', 'English'),
        ('Science', 'Science'),
    ]
    
    subject = models.CharField(max_length=20, choices=SUBJECT_CHOICES)
    question = models.CharField(max_length=200)
    correct_answer = models.CharField(max_length=100)
    incorrect_answer = models.CharField(max_length=100)

    def __str__(self):
        return self.question
