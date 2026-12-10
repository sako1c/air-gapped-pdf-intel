from pypdf import PdfReader
from openai import OpenAI

client = OpenAI(base_url="http://localhost:1235/v1", api_key="hors-ligne")

lecteur = PdfReader("rapport.pdf")
texte_pdf = ""
for page in lecteur.pages[:5]:
    texte_pdf += page.extract_text() + "\n"

print(f"PDF chargé ({len(lecteur.pages)} pages au total). Analyse en cours...")

reponse = client.chat.completions.create(
    model="qwen2.5-14b-instruct-1m",
    messages=[
        {"role": "system", "content": "Tu es un analyste du renseignement. Résume les points critiques et liste les entités (pays, entreprises, navires ou acteurs) mentionnés."},
        {"role": "user", "content": texte_pdf[:12000]}
    ]
)

print("\n--- SYNTHÈSE DU DOCUMENT ---")
print(reponse.choices[0].message.content)
