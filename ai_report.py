from groq import Groq

client = Groq(api_key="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")


def generate_report(inspection_text, thermal_observations):

    # LIMIT TEXT SIZE (important)
    inspection_text = inspection_text[:4000]

    prompt = f"""
You are a building diagnostics AI assistant.

Inspection Report (summary):
{inspection_text}

Thermal Observations from Image Analysis:
{thermal_observations}

Generate a Detailed Diagnostic Report.

Structure:

1 Property Issue Summary
2 Area-wise Observations
3 Probable Root Cause
4 Severity Assessment (with reasoning)
5 Recommended Actions

Rules:
- Avoid duplicate observations
- Combine inspection and thermal evidence logically
- Use clear client-friendly language
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return response.choices[0].message.content
