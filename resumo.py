from openai import OpenAI

client = OpenAI(api_key="SUA_API_KEY")

def gerar_resumo(texto):
    resposta = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "system", "content": "Resuma o texto abaixo em poucas linhas."},
                  {"role": "user", "content": texto}]
    )
    return resposta.choices[0].message.content

texto = "A inteligência artificial está transformando o mundo em diversas áreas..."
print(gerar_resumo(texto))
