from django.shortcuts import render, redirect, get_object_or_404
from .models import Member
from .forms import MemberForm

def member_list(request):
    members = Member.objects.all().order_by('-joined_date')
    form = MemberForm()
    
    if request.method == 'POST':
        form = MemberForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('member_list')
            
    return render(request, 'members/member_list.html', {
        'members': members,
        'form': form
    })

def member_update(request, pk):
    member = get_object_or_404(Member, pk=pk)
    if request.method == 'POST':
        form = MemberForm(request.POST, instance=member)
        if form.is_valid():
            form.save()
            return redirect('member_list')
    else:
        form = MemberForm(instance=member)
    
    # For a simple single page app, we might handle update via a separate page or modal
    # For now, let's provide a basic update view
    return render(request, 'members/member_form.html', {'form': form, 'member': member})

def member_delete(request, pk):
    member = get_object_or_404(Member, pk=pk)
    if request.method == 'POST':
        member.delete()
        return redirect('member_list')
    return render(request, 'members/member_confirm_delete.html', {'member': member})
