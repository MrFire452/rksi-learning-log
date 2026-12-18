from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_http_methods, require_POST

from django.db.models import Count, Max

from .forms import EntryForm, TopicForm
from .models import Entry, Topic


def index(request):
    if request.user.is_authenticated:
        return redirect('learning_logs:topics')
    return render(request, 'index.html')


@login_required
def topics(request):
    items = Topic.objects.filter(owner=request.user).annotate(
        count=Count('entry'), latest=Max('entry__date_added'),
    )
    return render(request, 'topics.html', {'topics': items})


@login_required
def topic(request, topic_id):
    item = get_object_or_404(Topic, pk=topic_id, owner=request.user)
    return render(request, 'topic.html', {'topic': item, 'entries': item.entry_set.all()})


@login_required
def new_topic(request):
    form = TopicForm(request.POST if request.method == 'POST' else None)
    if request.method == 'POST' and form.is_valid():
        item = form.save(commit=False)
        item.owner = request.user
        item.save()
        return redirect('learning_logs:topic', item.pk)
    return render(request, 'form.html', {'form': form, 'heading': 'Новая тема', 'back': '/topics/'})


def entry_form(request, item, entry=None):
    form = EntryForm(request.POST if request.method == 'POST' else None, instance=entry)
    if request.method == 'POST' and form.is_valid():
        note = form.save(commit=False)
        note.topic = item
        note.save()
        messages.success(request, 'Запись сохранена.')
        return redirect('learning_logs:topic', item.pk)
    return render(request, 'form.html', {
        'heading': 'Изменить запись' if entry else 'Новая запись',
        'form': form, 'subtitle': item.text, 'back': f'/topics/{item.pk}/',
    })


@login_required
def new_entry(request, topic_id):
    item = get_object_or_404(Topic, pk=topic_id, owner=request.user)
    return entry_form(request, item)


@login_required
def edit_entry(request, entry_id):
    entry = get_object_or_404(Entry, pk=entry_id, topic__owner=request.user)
    return entry_form(request, entry.topic, entry)


@login_required
@require_http_methods(['GET', 'POST'])
def delete_entry(request, entry_id):
    entry = get_object_or_404(Entry, pk=entry_id, topic__owner=request.user)
    if request.method == 'POST':
        entry.delete()
        return redirect('learning_logs:topic', entry.topic_id)
    return render(request, 'delete.html', {
        'object': entry, 'back': f'/topics/{entry.topic_id}/', 'heading': 'Удалить запись?',
    })
