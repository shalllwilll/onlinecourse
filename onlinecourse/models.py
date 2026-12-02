from django.db import models
from django.utils.timezone import now


class Instructor(models.Model):
    full_name = models.CharField(max_length=120)
    is_learner = models.BooleanField(default=False)

    def __str__(self):
        return self.full_name


class Learner(models.Model):
    full_name = models.CharField(max_length=120)
    occupation = models.CharField(max_length=120, default="Student")

    def __str__(self):
        return self.full_name


class Course(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField()
    pub_date = models.DateField(default=now)
    instructors = models.ManyToManyField(Instructor, blank=True)
    learners = models.ManyToManyField(Learner, blank=True)

    def __str__(self):
        return self.name


class Lesson(models.Model):
    title = models.CharField(max_length=200)
    order = models.IntegerField(default=0)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    content = models.TextField()

    def __str__(self):
        return self.title


class Question(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    lesson = models.ForeignKey(Lesson, on_delete=models.CASCADE, null=True, blank=True)
    question_text = models.CharField(max_length=500)
    grade = models.IntegerField(default=10)

    def __str__(self):
        return self.question_text

    def is_get_score(self, selected_ids):
        all_correct = set(self.choice_set.filter(is_correct=True).values_list("id", flat=True))
        selected = set(selected_ids)
        return all_correct == selected and len(all_correct) > 0


class Choice(models.Model):
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    choice_text = models.CharField(max_length=300)
    is_correct = models.BooleanField(default=False)

    def __str__(self):
        return self.choice_text


class Enrollment(models.Model):
    learner = models.ForeignKey(Learner, on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    date_enrolled = models.DateField(default=now)
    mode = models.CharField(max_length=30, default="audit")


class Submission(models.Model):
    enrollment = models.ForeignKey(Enrollment, on_delete=models.CASCADE)
    choices = models.ManyToManyField(Choice)
    submitted_at = models.DateTimeField(default=now)
