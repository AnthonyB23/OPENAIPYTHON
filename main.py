import os
from dotenv import load_dotenv
from openai import OpenAI

# Cargar variables del .env
load_dotenv()

# Crear cliente OpenAI
client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)

def consulta_basica():
    try:
        print("🤖 Enviando prompt a OpenAI...\n")

        response = client.chat.completions.create(
            model="gpt-3.5-turbo", 
            messages=[
                {
                    "role": "user",
                    "content": "Explica qué es la Inteligencia en 3 líneas"
                }
            ],
            max_tokens=150,
            temperature=0.7
        )

        respuesta = response.choices[0].message.content
        print("📝 Respuesta:", respuesta)
        print("\n💰 Tokens usados:", response.usage.total_tokens)

    except Exception as e:
        print("❌ Error:", str(e))


if __name__ == "__main__":
    consulta_basica()
