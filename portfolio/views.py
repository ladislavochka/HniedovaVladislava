from django.shortcuts import render
from django.http import HttpResponse
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Event
from .serializers import EventSerializer

PROJECTS = {
    "insights-rag-agent": {
        "title": "Operative Insights — NL-to-SQL & Hybrid RAG Agent",
        "category": "GENAI & AGENTIC AI",
        "description": (
            "Designed and deployed a multi-agent analytics assistant using LangGraph (stateful graphs, "
            "conditional routing, human-in-the-loop) and Gemini on Vertex AI. Implemented end-to-end hybrid RAG "
            "with Elasticsearch (BM25 + dense vector kNN search, reranking, and grounded citations) alongside "
            "natural-language-to-SQL generation over governed BigQuery schemas and semantic KPI definitions."
        ),
        "technologies": [
            "Python", "LangGraph", "LangChain", "Vertex AI (Gemini)",
            "Elasticsearch", "BigQuery", "RAG", "Guardrails"
        ],
        "image": "images/project1.png",
        "github_url": "https://github.com/ladislavochka/NL-to-SQL-and-Hybrid-RAG-AI-Agent",
    },
    "gcp-anomaly-forecast": {
        "title": "Serverless Revenue Anomaly & Forecasting Pipeline",
        "category": "ML & GCP PLATFORM",
        "description": (
            "Built and shipped an event-driven ML pipeline on GCP (Cloud Functions, Cloud Run, Pub/Sub, BigQuery) "
            "for automated revenue and ad-delivery anomaly detection and trend forecasting."
        ),
        "technologies": [
            "Python", "scikit-learn", "pandas", "GCP Cloud Run",
            "Cloud Functions", "Pub/Sub", "BigQuery", "IAM"
        ],
        "image": "images/project2.png",
        "github_url": "https://github.com/ladislavochka/ML-Pipeline-Project",
    },
    "enterprise-dify-mcp": {
        "title": "Multi-Agent Tool-Calling & AI Governance Hub",
        "category": "AGENTIC WORKFLOWS",
        "description": (
            "Engineered production AI assistants combining Dify, Make.ai, FastAPI microservices, and MCP "
            "(Model Context Protocol) tool calling with RBAC guardrails and prompt evaluation."
        ),
        "technologies": [
            "Dify", "Make.ai", "OpenAI / Claude",
            "sentence-transformers", "PostgreSQL", "Responsible AI"
        ],
        "image": "images/project3.png",
        "github_url": "https://drive.google.com/file/d/1KnlIn0HfGKYUNh5VZszP0bytnFmOhFXm/view?usp=drive_link",
    },
    "edki-cybersecurity-api": {
        "title": "EDKI Cybersecurity Exam Prep API (Gemini AI)",
        "category": "GENAI & BACKEND API",
        "description": (
            "FastAPI backend connected to Gemini to generate structured exam questions, "
            "answer options, and explanations by cybersecurity topic."
        ),
        "technologies": [
            "Python", "FastAPI", "Gemini API", "Pydantic", "Prompt Engineering"
        ],
        "image": "images/project4.png",
        "github_url": "https://github.com/ladislavochka/EDKI-tests",
    },
}

def home_view(request):
    return render(request, "portfolio/home.html", {"candidate": "Vladyslava Hniedova"})


def projects_view(request):
    return render(request, "portfolio/projects.html", {"projects": PROJECTS})


def project_detail_view(request, project_name):
    project = PROJECTS.get(project_name)
    if project is None:
        return render(request, "portfolio/project_not_found.html", status=404)
    return render(request, "portfolio/project_detail.html", {"project": project})


def skills_view(request):
    return render(request, "portfolio/skills.html")


def polls(request):
    return HttpResponse("Polls page")


@api_view(["GET"])
def event_list(request):
    events = Event.objects.all()
    city = request.query_params.get("city")
    min_seats = request.query_params.get("min_seats")

    if city:
        events = events.filter(city__iexact=city.strip())

    if min_seats is not None:
        try:
            min_seats = int(min_seats)
            if min_seats < 0:
                return Response(
                    {"error": "min_seats must be a non-negative integer."},
                    status=status.HTTP_400_BAD_REQUEST,
                )
        except ValueError:
            return Response(
                {"error": "min_seats must be an integer."},
                status=status.HTTP_400_BAD_REQUEST,
            )
        events = events.filter(available_seats__gte=min_seats)

    serializer = EventSerializer(events, many=True)
    return Response(serializer.data)