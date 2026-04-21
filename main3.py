import ollama
import json

response = ollama.generate(
    model="llama3.2:1b",
    prompt=(
        "Generate a list of 3 fictional space explorers and their favorite snacks. "
    ),
    system=("""You are a data formatter that outputs responses strictly in valid JSON.Rules you must follow:Output ONLY valid JSON. Do not include any explanation, comments, or extra text.The response must be directly parsable by standard JSON parsers (e.g., Python json.loads).Do not include markdown formatting, code blocks, or backticks.Use double quotes (") for all keys and string values.Ensure proper commas, brackets, and structure.Do not add trailing commas.If unsure, still return a valid JSON structure.

Output format:

{
  "explorers": [
    {
      "name": "string",
      "favorite_snack": "string"
    }
  ]
}"""),
    options={
        "temperature": 0.1  # lower = more reliable JSON
    }
)

# Raw model output
output = response["response"]
print("Raw Output:\n", output)

# Try parsing into Python dictionary
try:
    data = json.loads(output)
    print("\nParsed Python Object:\n", data)
except json.JSONDecodeError as e:
    print("\nFailed to parse JSON:", e)