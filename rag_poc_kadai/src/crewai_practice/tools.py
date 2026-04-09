from typing import List, Dict
from crewai.tools import tool
from vectorstore import build_or_load_vectorstore
from langchain_community.tools import DuckDuckGoSearchRun

# DuckDuckGoSearchRunのインスタンスを作成
search_tool = DuckDuckGoSearchRun()

def _retrieve_docs(query: str, k: int = 3) -> List[Dict]:
   try:
       vectorstore = build_or_load_vectorstore()
       retriever = vectorstore.as_retriever(search_kwargs={"k": k})

       docs = retriever.invoke(query)

       results = []
       for i, doc in enumerate(docs, start=1):
           results.append({
               "rank": i,
               "content": doc.page_content,
               "metadata": doc.metadata or {}
           })
       return results
   except Exception as e:
       print(f"❌ エラー発生: {type(e).__name__}: {e}")
       import traceback
       traceback.print_exc()
       return []


@tool("search_internal_documents")
def search_internal_documents(query: str) -> str:
   """
   業務ドキュメント（ローカルのFAISS）を検索して結果を返す。
   Args:
       query: 検索クエリ
   Returns:
       検索結果の文字列
   """
   results = _retrieve_docs(query, k=12)

   if not results:
       return "検索結果: 見つかりませんでした。"

   # Agentが読みやすいように整形して返す
   lines = ["【我が家の献立検索結果】"]
   for r in results:
       title = r["metadata"].get("source", "internal")
       lines.append(f"\n---\n[{r['rank']}] +source={title}\n{r['content']}")

   output = "\n".join(lines)
   return output

@tool("search_web")
def search_web(query: str) -> str:
   """
   Webを検索して結果を返す。
   Args:
       query: 検索クエリ
   Returns:
       検索結果の文字列
   """
   results = search_tool.run(query, k=10)

   if not results:
       return "検索結果: 見つかりませんでした。"

   # Agentが読みやすいように整形して返す
   return f"【作り方のポイント】{results}"