"""Reviews repository."""


class ReviewRepository:
    @staticmethod
    def get_for_car(car, approved_only=True):
        from apps.reviews.models import Review
        qs = Review.objects.select_related('user').filter(car=car)
        if approved_only:
            qs = qs.filter(is_approved=True)
        return qs.order_by('-created_at')

    @staticmethod
    def get_user_review_for_car(user, car):
        from apps.reviews.models import Review
        return Review.objects.filter(user=user, car=car).first()

    @staticmethod
    def create_or_update(user, car, rating, title='', text=''):
        from apps.reviews.models import Review
        review, _ = Review.objects.update_or_create(
            user=user,
            car=car,
            defaults={'rating': rating, 'title': title, 'text': text, 'is_approved': False},
        )
        return review
