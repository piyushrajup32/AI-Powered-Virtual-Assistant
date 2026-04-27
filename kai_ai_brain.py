def ai_response(text):
    try:
        from openai import OpenAI

        client = OpenAI(api_key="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")

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are KAI, a smart Hindi-English assistant."},
                {"role": "user", "content": text}
            ],
            max_tokens=100
        )

        return response.choices[0].message.content.strip()

    except Exception as e:
        print("AI fallback:", e)
        return None   # 🔥 IMPORTANT