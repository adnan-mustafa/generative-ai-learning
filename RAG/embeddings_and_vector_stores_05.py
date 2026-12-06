import truststore
truststore.inject_into_ssl()

import numpy as np

from langchain_google_genai import GoogleGenerativeAIEmbeddings

embeddings=GoogleGenerativeAIEmbeddings(model="gemini-embedding-001")

sentences=[
    "How many days of paid leave do employees get?",
    "Staff receive 24 days of annual vacation.",
    "Attention maps a query and key-value pairs to an output."
]

vectors=np.array(embeddings.embed_documents(sentences))
print(vectors.shape)
print(vectors)

unit=vectors/np.linalg.norm(vectors,axis=1,keepdims=True)
print(np.round(unit@unit.T,3))