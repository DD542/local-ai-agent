import ollama

reponse = ollama.chat(
    model="qwen2.5:14b",
    messages=[
        {"role": "user", "content": "Dis-moi bonjour en une phrase et confirme que tu tournes en local."}
    ],
)

print(reponse["message"]["content"])