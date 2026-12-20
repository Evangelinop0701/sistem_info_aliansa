# list_models.py
from google import genai

api_key = "AQ.Ab8RN6IRBf5RYAZj6TXk5ueCNZ15ba8TwC3Q5wiS0Q9-RSAKBQ"  # Ita nia chave

client = genai.Client(api_key=api_key)

try:
    # Tenta lista modelu sira
    modelos = client.models.list()
    print("📋 Modelu disponivel:")
    for model in modelos:
        print(f"  ✅ {model.name}")
except Exception as e:
    print(f"❌ Erro: {e}")