from django.shortcuts import render, redirect, get_object_or_404
from .models import Student, Course, Unit, StudentUnitResult


# ==============================
# DASHBOARD
# ==============================
from .models import Student, Course, Unit, StudentUnitResult

def dashboard(request):
    total_students = Student.objects.count()
    total_courses = Course.objects.count()
    total_units = Unit.objects.count()
    total_results = StudentUnitResult.objects.count()

    context = {
        'total_students': total_students,
        'total_courses': total_courses,
        'total_units': total_units,
        'total_results': total_results
    }

    return render(request, 'student_app/dashboard.html', context)


# ==============================
# COURSES CRUD
# ==============================
def course_list(request):
    courses = Course.objects.all()
    return render(request, 'student_app/course_list.html', {'courses': courses})


def add_course(request):
    if request.method == "POST":
        name = request.POST.get("name")
        code = request.POST.get("code")

        Course.objects.create(
            name=name,
            code=code
        )

        return redirect("course_list")

    return render(request, "student_app/add_course.html")


def edit_course(request, course_id):
    course = get_object_or_404(Course, id=course_id)

    if request.method == 'POST':
        course.name = request.POST.get('name')
        course.save()
        return redirect('course_list')

    return render(request, 'student_app/edit_course.html', {'course': course})


def delete_course(request, course_id):
    course = get_object_or_404(Course, id=course_id)
    course.delete()
    return redirect('course_list')


# ==============================
# STUDENTS CRUD
# ==============================
def student_list(request):
    students = Student.objects.select_related('course')
    return render(request, 'student_app/student_list.html', {'students': students})


def add_student(request):
    courses = Course.objects.all()

    if request.method == 'POST':
        name = request.POST.get('name')
        registration_number = request.POST.get('registration_number')
        course_id = request.POST.get('course')

        course = get_object_or_404(Course, id=course_id)

        Student.objects.create(
            name=name,
            registration_number=registration_number,
            course=course
        )

        return redirect('student_list')

    return render(request, 'student_app/add_student.html', {'courses': courses})


def edit_student(request, student_id):
    student = get_object_or_404(Student, id=student_id)
    courses = Course.objects.all()

    if request.method == 'POST':
        name = request.POST.get('name')
        registration_number = request.POST.get('registration_number')
        course_id = request.POST.get('course')

        if not course_id:
            return render(request, 'student_app/edit_student.html', {
                'student': student,
                'courses': courses,
                'error': 'Please select a course'
            })

        student.name = name
        student.registration_number = registration_number
        student.course = get_object_or_404(Course, id=course_id)
        student.save()

        return redirect('student_list')

    return render(request, 'student_app/edit_student.html', {
        'student': student,
        'courses': courses
    })


def delete_student(request, student_id):
    student = get_object_or_404(Student, id=student_id)
    student.delete()
    return redirect('student_list')


# ==============================
# UNITS CRUD (PER COURSE)
# ==============================


def unit_list(request, course_id):
    course = get_object_or_404(Course, id=course_id)

    units = Unit.objects.filter(course=course)

    context = {
        'course': course,
        'units': units
    }

    return render(request, 'student_app/unit_list.html', context)


def add_unit(request, course_id):
    course = get_object_or_404(Course, id=course_id)

    if request.method == 'POST':
        code = request.POST.get('code')
        name = request.POST.get('name')

        Unit.objects.create(
            code=code,
            name=name,
            course=course
        )

        return redirect('unit_list', course_id=course.id)

    return render(request, 'student_app/add_unit.html', {'course': course})


def edit_unit(request, unit_id):
    unit = get_object_or_404(Unit, id=unit_id)

    if request.method == 'POST':
        unit.code = request.POST.get('code')
        unit.name = request.POST.get('name')
        unit.save()
        return redirect('unit_list', course_id=unit.course.id)

    return render(request, 'student_app/edit_unit.html', {'unit': unit})


def delete_unit(request, unit_id):
    unit = get_object_or_404(Unit, id=unit_id)
    course_id = unit.course.id
    unit.delete()
    return redirect('unit_list', course_id=course_id)

# ==============================
# RESULTS CRUD
# ==============================
def student_results(request, student_id):
    student = get_object_or_404(Student, id=student_id)
    results = StudentUnitResult.objects.filter(student=student)

    context = {
        'student': student,
        'results': results
    }

    return render(request, 'student_app/student_results.html', context)

def result_list(request):

    query = request.GET.get('q')

    results = StudentUnitResult.objects.all()

    if query:
        results = results.filter(
            student__name__icontains=query
        ) | results.filter(
            student__registration_number__icontains=query
        )

    context = {
        'results': results
    }

    return render(request, 'student_app/result_list.html', context)


def view_results(request, student_id):
    student = Student.objects.get(id=student_id)
    return render(request, 'student_app/result_list.html', {'student': student})


def add_result(request):
    students = Student.objects.all()
    units = Unit.objects.all()

    if request.method == "POST":
        student_id = request.POST.get('student')
        unit_id = request.POST.get('unit')

        assignment = request.POST.get('assignment')
        cat = request.POST.get('cat')
        exam = request.POST.get('exam')

        student = Student.objects.get(id=student_id)
        unit = Unit.objects.get(id=unit_id)

        StudentUnitResult.objects.create(
            student=student,
            unit=unit,
            assignment=assignment,
            cat=cat,
            exam=exam
        )

        return redirect('result_list')

    return render(request, 'student_app/add_result.html', {
        'students': students,
        'units': units
    })


def edit_result(request, result_id):
    result = get_object_or_404(StudentUnitResult, id=result_id)
    students = Student.objects.all()
    units = Unit.objects.all()

    if request.method == 'POST':
        result.student = get_object_or_404(Student, id=request.POST.get('student'))
        result.unit = get_object_or_404(Unit, id=request.POST.get('unit'))
        result.assignment = request.POST.get('assignment')
        result.cat = request.POST.get('cat')
        result.exam = request.POST.get('exam')
        result.save()
        return redirect('result_list')

    return render(request, 'student_app/edit_result.html', {
        'result': result,
        'students': students,
        'units': units
    })


def delete_result(request, result_id):
    result = get_object_or_404(StudentUnitResult, id=result_id)
    result.delete()
    return redirect('result_list')

