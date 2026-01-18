#%%
from dotenv import load_dotenv
from perplexity import Perplexity
import os

load_dotenv()  # Cargar variables de entorno desde el archivo .env
print("PERPLEXITY_API_KEY:", os.getenv("PERPLEXITY_API_KEY"))
#%%
client = Perplexity() # Uses PERPLEXITY_API_KEY from .env file

completion = client.chat.completions.create(
    messages=[
        {
            "role": "user",
            "content": "Tell me about the latest developments in AI",
        }
    ],
    model="sonar",
)

print(f"Response: {completion.choices[0].message.content}")
# %% test chromadb import
import chromadb
client_crhomadb = chromadb.Client()
test_collection = client_crhomadb.create_collection(name="test_collection")
print("ChromaDB collection created:", test_collection.name)

# %%
