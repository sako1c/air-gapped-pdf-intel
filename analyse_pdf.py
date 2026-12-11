import os
from pypdf import PdfReader
from openai import OpenAI

client = OpenAI(base_url="http://localhost:1235/v1", api_key="hors-ligne")

lecteur = PdfReader("rapport.pdf")
texte_pdf = ""
for page in lecteur.pages[:4]:
    texte_pdf += page.extract_text() + "\n"

print(f"PDF chargé ({len(lecteur.pages)} pages). Rédaction en direct :\n")

consigne_systeme = """
Tu es un analyste stratégique senior. Rédige un rapport structuré en français avec :
## 1. Synthèse Exécutive (3 phrases avec les **points clés en gras**)
## 2. Points Clés (liste à puces détaillée avec **termes clés en gras**)
## 3. Tableau Récapitulatif

| Catégorie | Élément identifié | Détail important | Impact |
| :--- | :--- | :--- | :--- |
"""

flux = client.chat.completions.create(
    model="qwen2.5-14b-instruct-1m",
    stream=True,
    messages=[
        {"role": "system", "content": consigne_systeme},
        {"role": "user", "content": texte_pdf[:7000]}
    ]
)

rapport_final = ""
for morceau in flux:
    texte = morceau.choices[0].delta.content or ""
    print(texte, end="", flush=True)
    rapport_final += texte

with open("rapport_analyse.md", "w", encoding="utf-8") as f:
    f.write(rapport_final)

print("\n\n[SUCCÈS] Sauvegardé dans rapport_analyse.md")
os.system("code rapport_analyse.md")
