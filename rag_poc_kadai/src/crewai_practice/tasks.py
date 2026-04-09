from crewai import Task
from crewai_practice.agents import doc_researcher, web_researcher#, writer#, question_validator
from crewai_practice.tools import search_internal_documents, search_web

'''
validation_task = Task(
    description=(
        "ユーザーの質問は「{question}」。\n"
        "この質問が我が家の献立リスト(料理のレシピ：材料、作り方)に関連するか判定してください。\n"
        "関連する場合は「OK」のみを出力。\n"
        "関連しない場合は「NG: この質問は我が家の献立リストの範囲外です。料理のレシピに関する質問のみ回答できます。」を出力。\n"
    ),
    expected_output="「OK」または「NG: 理由」",
    agent=question_validator,
)
'''
search_doc_task = Task(
    description=(
        "ユーザーの質問は「{question}」。\n"
        "我が家の献立リスト検索ツールsearch_internal_documentsを使ってレシピを集めてください。\n"
        "出力は次の形式にしてください：\n"
        "1) 料理名: \n"
        "2) 材料: \n"
        "3) 作り方: \n"
        "4) 出典: \n"
        "※推測は禁止。レシピが無ければ『レシピなし』と書く。\n"
    ),
    expected_output="料理名と作り方を箇条書きでまとめたもの、または範囲外メッセージ",
    agent=doc_researcher,
    tools=[search_internal_documents],
    context=[],
)

search_web_task = Task(
    description=(
        "ユーザーの質問は「{question}」。\n"
        "前のタスクの出力が「レシピなし」の場合以外のみ、検索ツールsearch_webを使って作り方のコツを検索してください。\n"
        "「レシピなし」の場合は、検索せずに「我が家の献立にレシピがありません。」と出力してください。\n"
        "前のタスクの出力に、次の形式で出力を１００文字以内で追加してください：\n"
        "※作り方のコツ：\n"
        "※推測は禁止。作り方のコツが見つからなければ、『作り方のコツは見つかりません。』と書く。\n"
    ),
    expected_output="料理名と作り方を箇条書きでまとめたもの及び作り方のコツ、または範囲外メッセージまたはレシピなしメッセージ",
    agent=web_researcher,
    tools=[search_web],
    context=[search_doc_task],
)
'''
write_task = Task(
    description=(
        "ユーザーの質問は「{question}」。\n"
        "質問フィルターの判定結果を確認してください。\n"
        "判定が「NG」の場合は、「申し訳ございません。この質問は我が家の献立リストの範囲外です。料理のレシピに関する質問のみ回答できます。」と回答してください。\n"
        "判定が「OK」の場合は、前のタスクが集めた根拠と要点をもとに、ユーザー向けの最終回答を書いてください。\n"
        "ルール：\n"
        "- 根拠の範囲で答える（根拠が無い場合は分からないと明記）\n"
        "- 重要な条件や数値があれば明確に\n"
        "- 最後に出典を記載する\n"
    ),
    expected_output="根拠に基づいたユーザー向けの最終回答文、または範囲外メッセージ",
    agent=writer,
    context=[search_task],
)
'''