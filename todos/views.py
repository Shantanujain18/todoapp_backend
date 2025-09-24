from datetime import timedelta, date
import httpx
from django.db import transaction
from django.db.models import Count
from django.db.models.functions import TruncDate
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response

from .models import Todo
from .serializers import TodoSerializer

class TodoViewSet(viewsets.ModelViewSet):
    queryset = Todo.objects.all()
    serializer_class = TodoSerializer

    # POST /api/todos/{id}/toggle/
    @action(detail=True, methods=["post"])
    def toggle(self, request, pk=None):
        todo = self.get_object()
        todo.done = not todo.done
        todo.save(update_fields=["done", "updated_at"])
        return Response(self.get_serializer(todo).data)

    # POST /api/todos/clear_completed/
    @action(detail=False, methods=["post"])
    def clear_completed(self, request):
        with transaction.atomic():
            Todo.objects.filter(done=True).delete()
        # Return remaining (to match the frontend helper)
        qs = self.get_queryset()
        data = self.get_serializer(qs, many=True).data
        return Response(data)

    # GET /api/todos/suggest/   (3rd-party API integration)
    @action(detail=False, methods=["get"])
    def suggest(self, request):
        """
        Fetch a random activity from the Bored API and map it as a suggested todo title.
        """
        try:
            with httpx.Client(timeout=5.0) as client:
                r = client.get("https://www.boredapi.com/api/activity")
                r.raise_for_status()
                title = r.json().get("activity", "Try a quick walk")
        except Exception:
            title = "Read a tech article"
        return Response({"suggested_title": title})

    # GET /api/todos/report/?days=7   (simple reporting)
    @action(detail=False, methods=["get"])
    def report(self, request):
        """
        Returns:
          {
            "summary": {"total": X, "done": Y, "active": Z},
            "completions": [{"date": "2025-09-18", "count": 3}, ...]
          }
        """
        days = int(request.query_params.get("days", 7))
        days = max(1, min(days, 90))
        today = date.today()
        start = today - timedelta(days=days - 1)

        qs = Todo.objects.all()
        total = qs.count()
        done = qs.filter(done=True).count()
        active = total - done

        completions = (
            qs.filter(done=True, updated_at__date__gte=start, updated_at__date__lte=today)
              .annotate(d=TruncDate("updated_at"))
              .values("d")
              .annotate(count=Count("id"))
              .order_by("d")
        )
        return Response({
            "summary": {"total": total, "done": done, "active": active},
            "completions": [{"date": c["d"].isoformat(), "count": c["count"]} for c in completions],
        })
