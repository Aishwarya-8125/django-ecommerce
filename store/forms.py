from django import forms
from .models import Student
from .models import Employee


class StudentModelForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = [
            'first_name',
            'last_name',
            'email',
            'roll_number',
            'address',
            'mobile_number',
            'date_of_birth',
            'enrollment_date'
        ]

    

class StudentForm(forms.Form):
    first_name = forms.CharField(label="Enter first Name of the student.", max_length=150)
    last_name = forms.CharField(label="Enter last Name of the student.", max_length=150)
    email = forms.EmailField(label="Enter Email ID of the student.", max_length=254)
    password = forms.CharField(label="Enter Password", widget=forms.PasswordInput)
    roll_number = forms.IntegerField(label="Enter Roll number of the student.", max_value=999999)
    address = forms.CharField(label="Enter Address of the student.", widget=forms.Textarea)
    mobile_number = forms.CharField(label="Enter Mobile Number of the student.", max_length=15)
    date_of_birth = forms.DateField(
        label="Enter Date of Birth of the student.",
        widget=forms.SelectDateWidget(years=range(1980, 2031))
    )
    enrollment_date = forms.DateField(
        label="Enter Enrollment Date of the student.",
        widget=forms.SelectDateWidget(years=range(2000, 2031))
    )

class employeeForm(forms.Form):
    first_name = forms.CharField(label="Enter first Name of the employee.", max_length=100)
    last_name = forms.CharField(label="Enter last Name of the employee.", max_length=100)
    release_datee = forms.DateField(
        label="Enter Release Date of the employee.",
        widget=forms.SelectDateWidget(years=range(1980, 2031))
    )
    department_name = forms.CharField(label="Enter Department Name of the employee.", max_length=100)
    salary = forms.DecimalField(label="Enter Salary of the employee.", max_digits=10, decimal_places=2)
    joining_date = forms.DateField(
        label="Enter Joining Date of the employee.",
        widget=forms.SelectDateWidget(years=range(1980, 2031))
    )
    num_stars = forms.IntegerField(label="Enter Number of Stars for the employee.", min_value=0)

class AddEmployeeForm(forms.Form):
    metadata_first_name = forms.CharField(label="Enter first Name of the employee.", max_length=100)
    metadata_last_name = forms.CharField(label="Enter last Name of the employee.", max_length=100)
    metadata_release_date = forms.DateField(
        label="Enter Release Date of the employee.",                
        widget=forms.SelectDateWidget(years=range(1980, 2031))
    )
    metadata_department_name = forms.CharField(label="Enter Department Name of the employee.", max_length=100)
    metadata_salary = forms.DecimalField(label="Enter Salary of the employee.", max_digits=10
    , decimal_places=2)
    metadata_joining_date = forms.DateField(
        label="Enter Joining Date of the employee.",
        widget=forms.SelectDateWidget(years=range(1980, 2031))
    )
    metadata_num_stars = forms.IntegerField(label="Enter Number of Stars for the employee.",
    min_value=0)
    def save(self):
        from .models import Employee
        employee = Employee(
            first_name=self.cleaned_data['metadata_first_name'],
            last_name=self.cleaned_data['metadata_last_name'],
            release_date=self.cleaned_data['metadata_release_date'],
            department_name=self.cleaned_data['metadata_department_name'],
            salary=self.cleaned_data['metadata_salary'],
            joining_date=self.cleaned_data['metadata_joining_date'],
            num_stars=self.cleaned_data['metadata_num_stars']
        )
        employee.save()
        return employee
    
class cookieForm(forms.Form):
    key = forms.CharField(label="Enter Cookie Key", max_length=100)
    value = forms.CharField(label="Enter Cookie Value", max_length=100)
    max_age = forms.IntegerField(label="Enter Max Age (in seconds)", required=False)
    secure = forms.BooleanField(label="Secure Cookie", required=False)
    httponly = forms.BooleanField(label="HTTP Only Cookie", required=False)
    samesite = forms.ChoiceField(
    label="SameSite Policy",
    choices=[('Lax', 'Lax'), ('Strict', 'Strict'), ('None', 'None')],
    required=False
    )   
    
