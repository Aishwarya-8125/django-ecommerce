from django import forms 


class studentforms(forms.Form):
    first_name = forms.CharField(label="Enter first Name of the student.", max_length=150)
    last_name = forms.CharField(label="Enter last Name of the student.", max_length=150)
    email = forms.EmailField(label="Enter Email ID of the student.", max_length=254)
    password = forms.CharField(label="Enter Password", widget=forms.PasswordInput)
    roll_number = forms.IntegerField(label="Enter Roll Number of the student.",max_value=999999)
    address = forms.CharField(label="Enter Address of the student.", widget=forms.Textarea)
    mobile_number = forms.CharField(label="Enter Mobile Number of the student.", max_length=15)
    date_of_birth = forms.DateField(label="Enter Date of Birth of the student.", widget=forms.SelectDateWidget(years=range(1980, 2025)))
    gender = forms.ChoiceField(label="Select Gender of the student.", choices=[('M', 'Male'), ('F', 'Female'), ('O', 'Other')], widget=forms.RadioSelect)