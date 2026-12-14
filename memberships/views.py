from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required, permission_required
from .models import Membership
from .forms import MembershipForm, SearchForm

@login_required
@permission_required('memberships.view_membership', raise_exception=True)
def membership_list(request):
    form = SearchForm(request.GET)
    memberships = Membership.objects.all()
    can_search = request.user.has_perm('memberships.can_search')
    if can_search and form.is_valid() and form.cleaned_data['query']:
        q = form.cleaned_data['query']
        memberships = memberships.filter(client_name__icontains=q)
    return render(request, 'memberships/membership_list.html', {
        'memberships': memberships,
        'search_form': form,
        'can_search': can_search,
    })

@login_required
@permission_required('memberships.view_membership', raise_exception=True)
def membership_detail(request, pk):
    membership = get_object_or_404(Membership, pk=pk)
    return render(request, 'memberships/membership_detail.html', {'membership': membership})

@login_required
@permission_required('memberships.add_membership', raise_exception=True)
def membership_create(request):
    if request.method == 'POST':
        form = MembershipForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('membership_list')
    else:
        form = MembershipForm()
    return render(request, 'memberships/membership_form.html', {'form': form, 'title': 'Создание абонемента'})

@login_required
@permission_required('memberships.change_membership', raise_exception=True)
def membership_edit(request, pk):
    membership = get_object_or_404(Membership, pk=pk)
    if request.method == 'POST':
        form = MembershipForm(request.POST, instance=membership)
        if form.is_valid():
            form.save()
            return redirect('membership_detail', pk=pk)
    else:
        form = MembershipForm(instance=membership)
    return render(request, 'memberships/membership_form.html', {'form': form, 'title': 'Редактирование'})

@login_required
@permission_required('memberships.delete_membership', raise_exception=True)
def membership_delete(request, pk):
    membership = get_object_or_404(Membership, pk=pk)
    if request.method == 'POST':
        membership.delete()
        return redirect('membership_list')
    return render(request, 'memberships/membership_confirm_delete.html', {'membership': membership})
