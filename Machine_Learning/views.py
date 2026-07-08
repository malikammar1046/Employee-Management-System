from django.shortcuts import render
from .forms import BurnoutPredictionForm
from django.contrib.auth.decorators import login_required
import pickle, os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODEL_PATH = os.path.join(BASE_DIR, 'Machine_Learning/ml/burnout_model.pkl')

model = pickle.load(open(MODEL_PATH, 'rb'))

@login_required
def burnout_prediction(request):
    prediction_result = None

    if request.method == "POST":
        form = BurnoutPredictionForm(request.POST)
        if form.is_valid():
            data = [
                form.cleaned_data['monthly_hours'],
                form.cleaned_data['absent_days'],
                form.cleaned_data['overtime_hours'],
                form.cleaned_data['salary'],
                form.cleaned_data['late_days'],
                form.cleaned_data['performance_score'],
            ]

            prediction = model.predict([data])[0]

            prediction_result = (
                "High Burnout Risk Detected"
                if prediction == 1
                else
                "Employee is Healthy"
            )
    else:
        form = BurnoutPredictionForm()

    return render(request, 'machine_learning/burnout_form.html', {
        'form': form,
        'result': prediction_result
    })
