import os
from crewai import Agent, Task, Crew
from dotenv import load_dotenv

# 環境変数の読み込み
load_dotenv()

# 1. Agentの定義
# 検索担当：事実を集めるのが仕事
researcher = Agent(
   role="検索担当",
   goal="質問に必要な情報を正確に集める",
   backstory="事実を正確に調査し、情報を整理する。憶測を含めずデータに基づき行動する。",
   verbose=True,  # 思考過程を表示する設定
)

# 執筆担当：分かりやすく伝えるのが仕事
writer = Agent(
    role="執筆担当",
    goal="集めた情報を初心者にも分かりやすく解説する",
    backstory="技術的な内容を、非エンジニアや初心者に向けて噛み砕いて説明するのが得意。",
    verbose=True,
)

# 2. Taskの定義
# タスク1 : 調査
search_task = Task(
    description="Pythonの主な特徴と、初心者に推奨される理由を調査してください。",
    expected_output="Pythonの特徴とメリットのリスト",
    agent=researcher,
)

# タスク2：執筆
write_task = Task(
    description="調査担当が集めた情報を元に、プログラミング初心者へ向けた紹介記事を書いてください。",
    expected_output="初心者向けのPython紹介記事（Markdown形式）",
    agent=writer,
)

# 3. Crewの定義（チーム結成）
crew = Crew(
    agents=[researcher, writer],
    tasks=[search_task, write_task], # この順番で実行される
)

# 実行
if __name__ == "__main__":
   result = crew.kickoff()
   print("######################")
   print("## 最終成果物 ##")
   print(result)