from django.contrib import admin
from django.contrib.staticfiles import finders
from django.db import IntegrityError, transaction
from django.test import TestCase
from django.urls import reverse

from .models import Comment, CommentLike, Post, PostLike, User


class ModelTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.author = User.objects.create_user(
            username="author", password="test-pass-123"
        )
        cls.reader = User.objects.create_user(
            username="reader", password="test-pass-123"
        )
        cls.post = Post.objects.create(
            author=cls.author, title="First post", content="Text"
        )
        cls.comment = Comment.objects.create(
            post=cls.post, author=cls.reader, content="A comment"
        )

    def test_user_password_is_hashed(self):
        self.assertNotEqual(self.author.password, "test-pass-123")
        self.assertTrue(self.author.check_password("test-pass-123"))

    def test_post_and_comment_relationships(self):
        self.assertEqual(self.author.posts.get(), self.post)
        self.assertEqual(self.post.comments.get(), self.comment)
        self.assertEqual(self.reader.comments.get(), self.comment)

    def test_post_like_cannot_be_duplicated(self):
        PostLike.objects.create(user=self.reader, post=self.post)
        with self.assertRaises(IntegrityError), transaction.atomic():
            PostLike.objects.create(user=self.reader, post=self.post)
        self.assertEqual(self.post.likes.count(), 1)
        PostLike.objects.create(user=self.author, post=self.post)
        self.assertEqual(self.post.likes.count(), 2)

    def test_comment_like_cannot_be_duplicated(self):
        CommentLike.objects.create(user=self.author, comment=self.comment)
        with self.assertRaises(IntegrityError), transaction.atomic():
            CommentLike.objects.create(user=self.author, comment=self.comment)
        self.assertEqual(self.comment.likes.count(), 1)
        CommentLike.objects.create(user=self.reader, comment=self.comment)
        self.assertEqual(self.comment.likes.count(), 2)

    def test_delete_post_cascades_to_comments_and_likes(self):
        PostLike.objects.create(user=self.reader, post=self.post)
        CommentLike.objects.create(user=self.author, comment=self.comment)
        self.post.delete()
        self.assertFalse(Comment.objects.exists())
        self.assertFalse(PostLike.objects.exists())
        self.assertFalse(CommentLike.objects.exists())
        self.assertEqual(User.objects.count(), 2)

    def test_delete_user_cascades_to_own_content_and_likes(self):
        PostLike.objects.create(user=self.reader, post=self.post)
        CommentLike.objects.create(user=self.reader, comment=self.comment)
        self.reader.delete()
        self.assertFalse(Comment.objects.exists())
        self.assertFalse(PostLike.objects.exists())
        self.assertFalse(CommentLike.objects.exists())
        self.assertTrue(Post.objects.filter(pk=self.post.pk).exists())


class AdminAndApiTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.superuser = User.objects.create_superuser(
            username="admin_test", password="test-pass-123"
        )

    def test_all_models_registered_and_accessible_in_admin(self):
        self.assertTrue(
            self.client.login(
                username=self.superuser.username, password="test-pass-123"
            )
        )
        for model in (User, Post, Comment, PostLike, CommentLike):
            with self.subTest(model=model.__name__):
                self.assertTrue(admin.site.is_registered(model))
                name = (
                    f"admin:{model._meta.app_label}_"
                    f"{model._meta.model_name}_changelist"
                )
                self.assertEqual(
                    self.client.get(reverse(name)).status_code, 200
                )

    def test_health(self):
        response = self.client.get(reverse("health"))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"status": "ok"})

    def test_openapi_schema(self):
        response = self.client.get(
            reverse("schema"), HTTP_ACCEPT="application/vnd.oai.openapi+json"
        )
        self.assertEqual(response.status_code, 200)
        self.assertIn("/api/health/", response.json()["paths"])

    def test_swagger_and_local_assets(self):
        response = self.client.get(reverse("swagger-ui"))
        self.assertContains(response, "swagger-ui", status_code=200)
        self.assertIsNotNone(
            finders.find(
                "drf_spectacular_sidecar/swagger-ui-dist/swagger-ui-bundle.js"
            )
        )
