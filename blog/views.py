from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.contrib import messages
from django.urls import reverse_lazy
from django.http import JsonResponse
from .models import Post, Comment, Rating
from .forms import PostForm, CommentForm, RatingForm


class PostListView(ListView):
    """Display all blog posts with pagination"""
    model = Post
    template_name = 'blog/post_list.html'
    context_object_name = 'posts'
    paginate_by = 9
    ordering = ['-created_at']


class PostDetailView(DetailView):
    """Display a single post with comments and ratings"""
    model = Post
    template_name = 'blog/post_detail.html'
    context_object_name = 'post'
    slug_field = 'slug'
    slug_url_kwarg = 'slug'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['comment_form'] = CommentForm()
        context['rating_form'] = RatingForm()
        
        # Get user's rating if authenticated
        if self.request.user.is_authenticated:
            user_rating = Rating.objects.filter(
                post=self.object, 
                user=self.request.user
            ).first()
            context['user_rating'] = user_rating.score if user_rating else 0
        else:
            context['user_rating'] = 0
            
        return context


class PostCreateView(LoginRequiredMixin, CreateView):
    """Create a new blog post (requires login)"""
    model = Post
    form_class = PostForm
    template_name = 'blog/post_form.html'

    def form_valid(self, form):
        form.instance.author = self.request.user
        messages.success(self.request, 'Your post has been created!')
        return super().form_valid(form)


class PostUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    """Edit an existing post (only by the author)"""
    model = Post
    form_class = PostForm
    template_name = 'blog/post_form.html'
    slug_field = 'slug'
    slug_url_kwarg = 'slug'

    def form_valid(self, form):
        form.instance.author = self.request.user
        messages.success(self.request, 'Your post has been updated!')
        return super().form_valid(form)

    def test_func(self):
        post = self.get_object()
        return self.request.user == post.author


class PostDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    """Delete a post (only by the author)"""
    model = Post
    template_name = 'blog/post_confirm_delete.html'
    success_url = reverse_lazy('post-list')
    slug_field = 'slug'
    slug_url_kwarg = 'slug'

    def test_func(self):
        post = self.get_object()
        return self.request.user == post.author

    def delete(self, request, *args, **kwargs):
        messages.success(self.request, 'Your post has been deleted!')
        return super().delete(request, *args, **kwargs)


@login_required
def add_comment(request, slug):
    """Add a comment to a post"""
    post = get_object_or_404(Post, slug=slug)
    
    if request.method == 'POST':
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.post = post
            comment.author = request.user
            comment.save()
            messages.success(request, 'Your comment has been added!')
        else:
            messages.error(request, 'There was an error adding your comment.')
    
    return redirect('post-detail', slug=slug)


@login_required
def add_rating(request, slug):
    """Add or update a rating for a post"""
    post = get_object_or_404(Post, slug=slug)
    
    if request.method == 'POST':
        score = request.POST.get('score')
        
        if score:
            try:
                score = int(score)
                if 1 <= score <= 5:
                    rating, created = Rating.objects.update_or_create(
                        post=post,
                        user=request.user,
                        defaults={'score': score}
                    )
                    
                    # Return JSON for AJAX requests
                    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
                        return JsonResponse({
                            'success': True,
                            'average': post.average_rating(),
                            'user_score': score
                        })
                    
                    action = 'updated' if not created else 'added'
                    messages.success(request, f'Your rating has been {action}!')
                else:
                    messages.error(request, 'Rating must be between 1 and 5.')
            except ValueError:
                messages.error(request, 'Invalid rating value.')
    
    return redirect('post-detail', slug=slug)


def home(request):
    """Home page redirects to post list"""
    return redirect('post-list')
