import ollama

def generate_caption(image_path, objects):

    object_text = ", ".join(objects)

    prompt = f"""
You are describing an image.

Detected objects: {object_text}

Instructions:
- Describe ONLY these objects
- Do NOT add or invent anything else
- If unclear, say "uncertain"
- Keep the description short and direct

Provide the scene description now.
"""

    response = ollama.generate(
        model="llava",
        prompt=prompt,
        images=[image_path]
    )

    return response["response"]
