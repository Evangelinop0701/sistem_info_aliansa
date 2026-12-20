# apps/services/ai_correction.py
import json
import os
from django.conf import settings
from google import genai
from google.genai import types
from django.core.exceptions import ImproperlyConfigured
import time

def get_genai_client():
    """Initialize and return a GenAI client with proper error handling."""
    api_key = getattr(settings, 'GEMINI_API_KEY', None)
    
    if not api_key:
        api_key = os.environ.get('GEMINI_API_KEY')
    
    if not api_key:
        raise ImproperlyConfigured(
            "GEMINI_API_KEY is not configured. "
            "Please set it in settings.py or as an environment variable."
        )
    
    try:
        return genai.Client(api_key=api_key)
    except Exception as e:
        raise ImproperlyConfigured(f"Failed to initialize GenAI client: {str(e)}")

# Initialize client
try:
    client = get_genai_client()
except ImproperlyConfigured as e:
    print(f"Configuration Error: {e}")
    client = None


def korrige_resposta(pergunta, resposta_estudante):
    """
    Korrije resposta estudante ho Gemini AI.
    """
    
    if client is None:
        raise ValueError(
            "Gemini AI client not available. Please check your GEMINI_API_KEY configuration."
        )
    
    prompt = f"""
Ita mak avaliador akademiku ida.

Korrije resposta estudante bazeia ba pergunta no resposta estudante.

IMPORTANTE:
- Uza LIA TETUN DEIT.
- Labele uza Ingles, Portugues, ka Indonesia.
- Score tenki númeriku entre 0 no 100.
- Se resposta estudante parcialmente loos, fó score parcial.
- Se resposta estudante loos hotu, fó score aas.
- Se resposta estudante sala hotu, fó score kiik.

PERGUNTA:
{pergunta}

RESPOSTA ESTUDANTE:
{resposta_estudante}

Halo koreksaun no fó rezultadu ho estrutura JSON:

{{
    "score": 0,
    "resposta_korrige": "",
    "feedback": "",
    "sugestaun": ""
}}

REGRAS:
- score: Númeru 0-100 deit
- resposta_korrige: Resposta korretu, Tetun deit
- feedback: Esplikasaun ba score, Tetun deit
- sugestaun: Sugestaun atu hadiak, Tetun deit

Retorna JSON deit.
"""
    
    # Modelu sira ne'ebé disponivel
    modelos = [
        # "gemini-3.7-flash",        # ✅ Foun liu
        "gemini-3.6-flash",        # ✅ Google rekomenda
        "gemini-3.5-flash",        # ✅ Estável
        "gemini-3.1-flash-lite",   # ✅ Leve
    ]
    
    ultimo_erro = None
    
    for modelo in modelos:
        try:
            print(f"🔄 Tenta modelo: {modelo}")
            
            response = client.models.generate_content(
                model=modelo,  # String ida de'it
                contents=prompt,
                config=types.GenerateContentConfig(
                    response_mime_type="application/json",
                    response_schema={
                        "type": "OBJECT",
                        "properties": {
                            "score": {"type": "NUMBER"},
                            "resposta_korrige": {"type": "STRING"},
                            "feedback": {"type": "STRING"},
                            "sugestaun": {"type": "STRING"},
                        },
                        "required": ["score", "resposta_korrige", "feedback", "sugestaun"],
                    },
                    temperature=0.3,
                    top_p=0.95,
                ),
            )
            
            resultado = json.loads(response.text)
            
            # Validasaun
            required_fields = ['score', 'resposta_korrige', 'feedback', 'sugestaun']
            for field in required_fields:
                if field not in resultado:
                    raise ValueError(f"Missing required field: {field}")
            
            resultado['score'] = int(float(resultado['score']))
            resultado['score'] = max(0, min(100, resultado['score']))
            
            print(f"✅ Modelo {modelo} funsiona!")
            return resultado
            
        except Exception as e:
            ultimo_erro = str(e)
            print(f"❌ Modelo {modelo} falha: {ultimo_erro}")
            
            # Se erru "no longer available", tenta modelu seluk
            if "no longer available" in str(e):
                print(f"⏭️ Modelu {modelo} tuan ona, tenta seluk...")
                continue
                
            # Se erru API key, para
            if "API key" in str(e) or "INVALID_ARGUMENT" in str(e):
                raise ValueError(f"Invalid API key: {str(e)}")
            
            # Se 404, tenta modelu seluk
            if "404" in str(e) or "not found" in str(e).lower():
                continue
                
            # Erru seluk, espera no tenta fali
            if modelo != modelos[-1]:
                time.sleep(0.5)
    
    raise Exception(f"AI correction failed. Last error: {ultimo_erro}")