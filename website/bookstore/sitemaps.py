from django.contrib.sitemaps import Sitemap
from django.urls import reverse
from .models import Product, Category, Author, Publisher


class StaticViewSitemap(Sitemap):
    changefreq = 'weekly'
    priority = 0.7

    def items(self):
        return [
            'home',
            'filter',
            'book.newely',
            'book.old',
            'book.recently',
            'book.combo',
            'book.top_selling',
            'about-us',
            'contact-us',
            'privacy-policy',
            'terms-condition',
            'return-refund',
        ]

    def location(self, item):
        return reverse(item)


class ProductSitemap(Sitemap):
    changefreq = 'weekly'
    priority = 0.9

    def items(self):
        return Product.objects.filter(status='published').order_by('-updated_at')

    def lastmod(self, obj):
        return obj.updated_at


class CategorySitemap(Sitemap):
    changefreq = 'weekly'
    priority = 0.8

    def items(self):
        return Category.objects.all().order_by('cat_name')


class AuthorSitemap(Sitemap):
    changefreq = 'monthly'
    priority = 0.6

    def items(self):
        return Author.objects.all().order_by('author_name')


class PublisherSitemap(Sitemap):
    changefreq = 'monthly'
    priority = 0.6

    def items(self):
        return Publisher.objects.all().order_by('publisher_name')
