from langchain_groq import ChatGroq
from langchain_classic.chains import RetrievalQA
from app.db.vectordb import load_vectorstore
from app.config.app_config import GROQ_API_KEY, MODEL

vectorstore = load_vectorstore()

llm = ChatGroq(
    groq_api_key=GROQ_API_KEY,
    model_name=MODEL
)

retriever = vectorstore.as_retriever(search_kwargs={
     "k": 5
})

#retriever = vectorstore.as_retriever(search_type="similarity")
#print(docs)
qa_chain = RetrievalQA.from_chain_type(llm=llm, retriever=retriever)

def get_answer(question):
    response = qa_chain.invoke({"query": question})
    result = response["result"]

    # structured output
    return {
        "answer": result,
        "confidence": "high"  # you can compute similarity later
    }