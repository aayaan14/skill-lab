import ollama
import base64
image_paths = ["Linkedin.jpg","Green-AI.png"]

images_base64=[]
for i in image_paths:
    with open(i , "rb") as f:
        image_bytes= f.read()
        images_base64.append(base64.b64encode(image_bytes).decode("utf-8"))

response = ollama.generate(model="gemma4:e2b", images=images_base64,
                          prompt="Generate a 1-sentence action movie pitch that connects these two images.",
                          stream=True)
for i in response:
    print(i["response"],end="")
