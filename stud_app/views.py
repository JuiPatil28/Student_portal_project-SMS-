from django.shortcuts import render,redirect
from stud_app.models import Student

# Create your views here.
def home_view(request):
    return render(request,'stud_app/index.html')


def get_all_Student(request):
    db=Student.objects.all()
    context={"students":db}
    return render(request,"stud_app/display.html",context) 

def insert_Student(request):
    if request.method=="POST":
        r= request.POST.get("roll")
        nm= request.POST.get("name")
        sbj= request.POST.get("subject")
        m= request.POST.get("marks")

        obj=Student(roll=r,s_name=nm,Subject=sbj,Marks=m)
        obj.save()


    
        return redirect("/students/")
    return render(request,"stud_app/add.html")


def update_view(request, roll):
    student = Student.objects.get(roll=roll)

    if request.method == "POST":
        student.roll = request.POST.get('roll')
        student.name = request.POST.get('name')
        student.subject = request.POST.get('subject')
        student.marks = request.POST.get('marks')
        student.save()

        return redirect("update.html")

    return render(request, 'stud_app/update.html', {'data': student})

