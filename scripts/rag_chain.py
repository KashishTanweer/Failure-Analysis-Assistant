from transformers import pipeline
from operator import itemgetter
from langchain_huggingface import (
    HuggingFacePipeline,
    HuggingFaceEmbeddings )
from langchain_chroma import Chroma
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

db = Chroma(
    persist_directory="../chroma_db",
    embedding_function=embeddings
)

retriever = db.as_retriever(search_kwargs={"k":5})


pipe = pipeline(
    "text-generation",
    model="Qwen/Qwen2.5-1.5B-Instruct",
    max_new_tokens=256,
    do_sample=False
)

llm = HuggingFacePipeline(pipeline=pipe)


prompt = PromptTemplate(

template="""
You are an expert UAV Failure Analysis Assistant.

Analyze the retrieved incidents.

Use only the information present in the context.

Context:
{context}


Question:
{question}


Provide:

Probable Cause:
Identify the most likely cause from the incidents.

Similar Incidents:
List Incident IDs found in context.

Corrective Actions:
List actions mentioned in context.

Preventive Actions:
List preventive actions mentioned in context.


If no relevant incidents exist,
write "No similar incidents found".

"""
)

def format_docs(docs):
    unique = []
    seen = set()

    for doc in docs:
        if doc.page_content not in seen:
            unique.append(doc.page_content)
            seen.add(doc.page_content)

    return "\n\n".join(unique)


parser = StrOutputParser()

chain = ({ 
    "context": itemgetter("question") | retriever | format_docs, "question": itemgetter("question") } | prompt | llm | parser
)

response = chain.invoke({
"question":"Battery temperature reached 60C"
})

print(response)

chain.get_graph().print_ascii()
