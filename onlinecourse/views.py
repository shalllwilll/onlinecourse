from django.shortcuts import get_object_or_404, render
from django.http import HttpResponseRedirect
from django.urls import reverse
from .models import Course, Choice, Submission, Enrollment


def submit(request, course_id):
    course = get_object_or_404(Course, pk=course_id)
    enrollment = Enrollment.objects.filter(course=course).first()
    if request.method == "POST" and enrollment:
        submission = Submission.objects.create(enrollment=enrollment)
        selected_ids = []
        for key, val in request.POST.items():
            if key.startswith("choice_"):
                choice = get_object_or_404(Choice, pk=int(val))
                submission.choices.add(choice)
                selected_ids.append(choice.id)
        return HttpResponseRedirect(
            reverse(
                "onlinecourse:show_exam_result",
                args=(course.id, submission.id),
            )
        )
    return HttpResponseRedirect(
        reverse("onlinecourse:course_details", args=(course.id,))
    )


def show_exam_result(request, course_id, submission_id):
    course = get_object_or_404(Course, pk=course_id)
    submission = get_object_or_404(Submission, pk=submission_id)
    selected_ids = list(submission.choices.values_list("id", flat=True))
    total_score = 0
    max_score = 0
    for question in course.question_set.all():
        max_score += question.grade
        if question.is_get_score(selected_ids):
            total_score += question.grade
    score_pct = int((total_score / max_score) * 100) if max_score > 0 else 0
    context = {
        "course": course,
        "submission": submission,
        "selected_ids": selected_ids,
        "grade": score_pct,
        "total_score": total_score,
        "max_score": max_score,
    }
    return render(request, "onlinecourse/exam_result_bootstrap.html", context)
