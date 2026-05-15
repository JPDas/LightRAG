import asyncio
from lightrag import LightRAG, QueryParam
from lightrag.llm.openai import gpt_4o_mini_complete, openai_embed

# Define the exact same working directory you used during indexing
WORKING_DIR = "./content" 

async def query_rag():
    # 1. Re-instantiate LightRAG pointing to your existing directory
    rag = LightRAG(
        working_dir=WORKING_DIR,
        llm_model_func=gpt_4o_mini_complete,
        embedding_func=openai_embed 
    )
    
    # 2. Re-initialize storages to load the existing graph from disk
    await rag.initialize_storages()
    
    # 3. Execute the query asynchronously using .aquery
    print("Executing Hybrid Search Query...")
    response = await rag.aquery(
        "what is Anaconda?", 
        param=QueryParam(mode="hybrid")
    )
    
    print("\n--- Answer ---")
    print(response)

# Execute the async function
if __name__ == "__main__":
    asyncio.run(query_rag())