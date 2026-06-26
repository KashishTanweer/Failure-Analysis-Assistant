import streamlit as st
from operator import itemgetter
from transformers import pipeline
from langchain_huggingface import (HuggingFaceEmbeddings, HuggingFacePipeline )
from langchain_chroma import Chroma
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

st.set_page_config(
    page_title="UAV Failure Analysis Assistant",
    page_icon="🛩️",
    layout="wide"
)

st.title("🛩️ UAV Failure Analysis Assistant")
st.markdown(
    "Analyze UAV subsystem failures using Retrieval Augmented Generation" )

@st.cache_resource
def load_embeddings():
    return HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )
embeddings = load_embeddings()

@st.cache_resource
def load_db():
    return Chroma(
        persist_directory="chroma_db",
        embedding_function=embeddings )

db = load_db()

retriever = db.as_retriever( search_kwargs={"k":5} )

@st.cache_resource
def load_llm():
    pipe = pipeline(
        "text-generation",
        model="Qwen/Qwen2.5-1.5B-Instruct",
        max_new_tokens=256,
        do_sample=False
    )
    return HuggingFacePipeline( pipeline=pipe
)
llm = load_llm()

prompt = PromptTemplate(
template="""You are an expert UAV Failure Analysis Assistant.
Answer ONLY from the provided context.
If information is unavailable, reply:
Not found in retrieved incidents.

Context: {context} Question: {question}

Return exactly:
Probable Cause:
Similar Incident IDs:
Corrective Actions:
Preventive Actions: """,
input_variables=[ "context", "question" ] )

def format_docs(docs):
    unique = []
    seen = set()
    for doc in docs:
        if doc.page_content not in seen:
            unique.append(
                doc.page_content )
            seen.add(
                doc.page_content )

    return "\n\n".join(
        unique
    )

parser = StrOutputParser()

chain = ( {
"context": itemgetter( "question" ) | retriever | format_docs, "question": itemgetter ("question" ) } | prompt | llm | parser 
)

query = st.text_input(

"Enter Failure Symptom",
placeholder="Battery temperature reached 60C" )

if st.button("Analyze Failure"):
    if query:
        with st.spinner("Analyzing..." ):
            response = chain.invoke({ "question":query }    )
        st.success("Analysis Complete")

        st.markdown( response )
