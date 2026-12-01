from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render

from .forms import StudentForm
from .models import Student


@login_required
def student_list(request):
    query = request.GET.get("q", "").strip()
    students = Student.objects.all()
    if query:
        students = students.filter(
            Q(name__icontains=query)
            | Q(roll_number__icontains=query)
            | Q(course__icontains=query)
        )
    return render(request, "students/list.html", {"students": students, "query": query})


@login_required
def student_form(request, pk=None):
    """Add a new student (no pk) or edit an existing one."""
    student = get_object_or_404(Student, pk=pk) if pk else None
    form = StudentForm(request.POST or None, instance=student)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Student saved.")
        return redirect("student_list")
    return render(request, "students/form.html", {"form": form, "student": student})


@login_required
def student_delete(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == "POST":
        student.delete()
        messages.success(request, "Student deleted.")
        return redirect("student_list")
    return render(request, "students/delete.html", {"student": student})
