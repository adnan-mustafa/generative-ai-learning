# Loading text files with TextLoader and DirectoryLoader
# A loader takes a path and returns a list of Documents. TextLoader is used to load one file
# and DirectoryLoader for a whole folder. We import them from langchain_community.document_loaders, 
# and the loaders need pip install langchain-community.

import truststore
truststore.inject_into_ssl()

import os

from langchain_community.document_loaders import TextLoader,DirectoryLoader

os.makedirs("text_files",exist_ok=True)

notes={
    "python_intro.txt": "Python is a high-level programming language.\nIt is used for web apps, data science and automation.",
    "machine_learning.txt": "Machine learning lets computers learn patterns from data.\nSupervised learning uses labelled examples.",
}

for name,text in notes.items():
    with open(f"text_files/{name}","w",encoding="utf-8") as f:
        f.write(text)

one=TextLoader("text_files/python_intro.txt").load()
print(len(one),one[0].metadata)
print(one)

many=DirectoryLoader(
    "text_files",glob="**/*.txt",loader_cls=TextLoader,loader_kwargs={"encoding":"utf-8"}
).load()

print(len(many),sorted(d.metadata["source"] for d in many))
print(many)