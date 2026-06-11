from groq import Groq


def get_response(
    api_key: str,
    model_name: str,
    system_prompt: str,
    temperature: float,
    messages: list,
    user_input: str,
) -> str:
    client = Groq(api_key=api_key)

    history = [{"role": "system", "content": system_prompt}]
    for m in messages:
        history.append({"role": m["role"], "content": m["content"]})
    history.append({"role": "user", "content": user_input})

    response = client.chat.completions.create(
        model=model_name,
        messages=history,
        temperature=temperature,
    )
    return response.choices[0].message.content