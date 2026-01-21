from django.conf import settings
from langchain_openai import ChatOpenAI


def get_openai_api_key():
    # ApiKey.objects.get(provider='openai', org='CFE)
    return settings.OPENAI_API_KEY


def get_openai_model(model=None):
    if model is None:
        model = "groq/llama-3.3-70b-versatile"  # Default to free Groq model
    
    # Check if using Ollama (local, free)
    if model.startswith("ollama/"):
        from langchain_ollama import ChatOllama
        model_name = model.replace("ollama/", "")
        return ChatOllama(
            model=model_name,
            temperature=0,
        )
    
    # Check if using Groq (free API with high rate limits)
    elif model.startswith("groq/"):
        from langchain_groq import ChatGroq
        model_name = model.replace("groq/", "")
        groq_api_key = getattr(settings, 'GROQ_API_KEY', None)
        if not groq_api_key:
            raise ValueError("GROQ_API_KEY not set in settings. Get one free at https://console.groq.com")
        return ChatGroq(
            model=model_name,
            temperature=0,
            max_retries=2,
            api_key=groq_api_key,
        )
    
    # Default to OpenAI
    else:
        return ChatOpenAI(
            model=model,
            temperature=0,
            max_retries=2,
            api_key=get_openai_api_key(), 
        )