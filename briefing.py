from openai import OpenAI

client = OpenAI(base_url="http://localhost:1235/v1", api_key="hors-ligne")

rapport_brut = """
Le cargo MV Stella (pavillon du Panama) a coupé son transpondeur AIS 
pendant 36 heures au large de Tobrouk avant de réapparaître avec un tirant d'eau 
plus profond, puis a mis le cap vers un port contrôlé par une milice locale.
"""

reponse = client.chat.completions.create(
    model="qwen2.5-14b-instruct-1m",
    messages=[
        {"role": "system", "content": "Tu es un analyste du renseignement maritime. Extrais les faits clés et évalue le risque en 4 lignes maximum."},
        {"role": "user", "content": rapport_brut}
    ]
)

print("\n--- RAPPORT IA HORS-LIGNE ---")
print(reponse.choices[0].message.content)
