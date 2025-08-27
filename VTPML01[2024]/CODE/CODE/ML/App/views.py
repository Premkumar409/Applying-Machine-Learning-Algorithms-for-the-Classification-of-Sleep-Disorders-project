from django.shortcuts import render, redirect
import pickle
import joblib
import numpy as np
from django.http import HttpResponse
from sklearn.preprocessing import StandardScaler
from django.contrib.auth.models import User
from django.contrib.auth import authenticate ,login as auth_login,logout


# Load the saved model
Tmodel = pickle.load(open("randomforest.pkl", "rb"))
scaler_d = pickle.load(open("scaler.pkl", "rb"))  


## Home page view
def home(request):
    return  render(request, 'home.html')

#Register Page view
def register(request):
    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")
        input = User.objects.create_user(username,email,password)
        input.save()
        msg = "user Created Sucessfully..........!"
        return redirect('login')
    else:
        msg="somthing is wrong..!"
    return render(request, 'register.html', {"msg":msg}) 
    
#Login Page view
def custom_login(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        
        user = authenticate(username=username, password=password)
        
        if user is not None:
            auth_login(request, user)
            return redirect('upload')  
    return render(request, 'login.html')


# Upload Page View
def upload(request):
    if request.method == "POST":
        # Extract form data
        Gender = request.POST.get('Gender')
        Age = float(request.POST.get('Age'))
        Occupation = int(request.POST.get('Occupation'))
        Sleep_Duration = float(request.POST.get('sleep_duration'))
        Quality_of_Sleep = int(request.POST.get('quality_of_sleep'))
        Physical_Activity_Level = int(request.POST.get('physical_activity_level'))
        Stress_Level = int(request.POST.get('stress_Level'))
        BMI_Category = int(request.POST.get('BMI_category'))
        Heart_Rate = float(request.POST.get('heart_rate'))
        Daily_Steps = float(request.POST.get('Daily_steps'))
        BloodPressure_Upper = float(request.POST.get('BloodPressure_Upper'))
        BloodPressure_Lower = float(request.POST.get('BloodPressure_Lower'))

        data = [[Gender, Age, Occupation, Sleep_Duration, Quality_of_Sleep, 
                 Physical_Activity_Level, Stress_Level, BMI_Category, 
                 Heart_Rate, Daily_Steps, BloodPressure_Upper, BloodPressure_Lower]]
        data_array = np.array(data, dtype=float)
        data_array_scaled = scaler_d.transform(data_array) 

        output = Tmodel.predict(data_array_scaled)
        if output == 0:
            result = "Insomnia"
        elif output == 1:
            result = "None"
        else:
            result = "Sleep Apnea"
        return render(request, 'predection.html', {'result': result})
    return render(request, 'upload.html')


#upload Page view
def predection(request):
    return render(request, 'predection.html')

def abstract(request):
    return render(request, 'abstract.html')


def graph(request):
    return render(request, 'graph.html')