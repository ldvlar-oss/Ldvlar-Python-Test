from openai import OpenAI
import os

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

system_prompt = (
    "Du är en noggrann men kortfattad assistent. "
    "Svara alltid på svenska. Var tydlig, undvik utfyllnad. "
    "Rätta stavfel tyst. Fråga högst två korta följdfrågor endast om nödvändigt för korrekthet."
)

completion = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": "Hur ser tabellen ut i Superetten för herrar. Du hittar tabellen på denna websida:https://www.svenskfotboll.se/serier-cuper/tabell-och-resultat/superettan-2025/123863/ ?"}
    ],
    temperature=0.2
)

print(completion.choices[0].message.content)
