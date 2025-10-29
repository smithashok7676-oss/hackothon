from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate
from django.contrib import messages
from django.http import JsonResponse
from .forms import RegisterForm, LoginForm, WasteUploadForm
from .models import WasteReport, UserPoints, PointTransaction
import random
import json
# TensorFlow model loading removed as prediction is simulated

# ---------------- EXISTING VIEWS ----------------

def home(request):
    return render(request, 'myapp/home.html')

def dashboard(request):
    if not request.user.is_authenticated:
        return redirect('login')
    return render(request, 'myapp/dashboard.html')

def admin_dashboard(request):
    try:
        user_profile = request.user.userprofile
        if user_profile.role != 'municipal':
            return redirect('home')
    except:
        return redirect('home')

    waste_reports = WasteReport.objects.all().order_by('-created_at')
    reports_data = [{
        'id': r.id,
        'latitude': r.latitude,
        'longitude': r.longitude,
        'status': r.status,
        'waste_type': r.waste_type,
        'image_url': r.image.url,
        'user': r.user.username,
        'date': r.created_at.strftime('%Y-%m-%d %H:%M:%S'),
        'assigned_team': r.assigned_team
    } for r in waste_reports]

    return render(request, 'myapp/admin_dashboard.html', {
        'waste_reports': waste_reports,
        'reports_data': json.dumps(reports_data)
    })

def mark_cleaned(request, report_id):
    try:
        user_profile = request.user.userprofile
        if user_profile.role != 'municipal':
            return JsonResponse({'success': False, 'error': 'Unauthorized'}, status=403)
    except:
        return JsonResponse({'success': False, 'error': 'Unauthorized'}, status=403)
    try:
        report = WasteReport.objects.get(id=report_id)
        report.status = 'Cleaned'
        report.save()
        return JsonResponse({'success': True})
    except WasteReport.DoesNotExist:
        return JsonResponse({'success': False, 'error': 'Report not found'}, status=404)

def assign_team(request, report_id):
    try:
        user_profile = request.user.userprofile
        if user_profile.role != 'municipal':
            return JsonResponse({'success': False, 'error': 'Unauthorized'}, status=403)
    except:
        return JsonResponse({'success': False, 'error': 'Unauthorized'}, status=403)
    if request.method == 'POST':
        team_name = request.POST.get('team_name')
        try:
            report = WasteReport.objects.get(id=report_id)
            report.assigned_team = team_name
            report.status = 'In Progress'
            report.save()
            return JsonResponse({'success': True})
        except WasteReport.DoesNotExist:
            return JsonResponse({'success': False, 'error': 'Report not found'}, status=404)
    return JsonResponse({'success': False, 'error': 'Method not allowed'}, status=405)

def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.first_name = form.cleaned_data['name']
            user.username = form.cleaned_data['email']
            user.save()

            from .models import UserProfile
            UserProfile.objects.create(user=user, role=form.cleaned_data['role'])

            login(request, user)
            messages.success(request, 'Registration successful.')
            return redirect('dashboard')
    else:
        form = RegisterForm()
    return render(request, 'myapp/register.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        form = LoginForm(data=request.POST)
        if form.is_valid():
            user = authenticate(username=form.cleaned_data['username'], password=form.cleaned_data['password'])
            if user is not None:
                from .models import UserProfile
                try:
                    user_profile = UserProfile.objects.get(user=user)
                    if user_profile.role == form.cleaned_data['role']:
                        login(request, user)
                        messages.success(request, 'Login successful.')
                        if user_profile.role == 'municipal':
                            return redirect('admin_dashboard')
                        else:
                            return redirect('dashboard')
                    else:
                        messages.error(request, 'Role mismatch.')
                except:
                    messages.error(request, 'Profile not found.')
            else:
                messages.error(request, 'Invalid credentials.')
    else:
        form = LoginForm()
    return render(request, 'myapp/login.html', {'form': form})

# ✅ AI Integrated upload_waste
def upload_waste(request):
    if not request.user.is_authenticated:
        return redirect('login')

    prediction = None
    guidance = None
    points_earned = None
    coupon = None

    if request.method == 'POST':
        form = WasteUploadForm(request.POST, request.FILES)
        if form.is_valid():
            image_file = request.FILES['image']

            # 🧠 Simulate AI model prediction
            waste_types = ['Plastic', 'Organic', 'Metal', 'Paper', 'Glass']
            prediction = random.choice(waste_types)

            # ♻ Disposal guidance
            guidance_messages = {
                'Plastic': "Nearest Plastic bin: Block A — Recycle Zone",
                'Metal': "Nearest Metal bin: Workshop area — Bin 3",
                'Organic': "Nearest Compost bin: Garden area — Bin 1",
                'Paper': "Nearest Paper bin: Office area — Bin 2",
                'Glass': "Nearest Glass bin: Storage area — Bin 4"
            }
            guidance = guidance_messages.get(prediction, "No bin info available. Please report waste location.")

            # 🏆 Add reward points
            user_points, created = UserPoints.objects.get_or_create(user=request.user)
            user_points.total_points += 10
            user_points.save()

            PointTransaction.objects.create(
                user=request.user,
                action_type='disposal',
                waste_type=prediction,
                points=10
            )

            points_earned = 10
            coupon = f"EcoReward: 10% off for recycling {prediction} waste!"

    else:
        form = WasteUploadForm()

    return render(request, 'myapp/upload_waste.html', {
        'form': form,
        'prediction': prediction,
        'guidance': guidance,
        'points_earned': points_earned,
        'coupon': coupon
    })