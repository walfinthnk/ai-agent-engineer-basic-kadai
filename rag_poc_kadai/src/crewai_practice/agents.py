from dotenv import load_dotenv
load_dotenv()

from crewai import Agent
'''
question_validator = Agent(
    role="質問フィルター",
    goal="質問が我が家の献立リスト(料理のレシピ：材料、作り方)に関連するかを判定する",
    backstory=(
        "質問の妥当性を判定する。"
        "我が家の献立リストは料理のレシピ：材料、作り方)に関する内容のみを含む。"
        "質問がこれらのトピックに関連する場合は「OK」、関連しない場合は「NG」と判定する。"
    ),
    tools=[],
)
'''
doc_researcher = Agent(
    role="検索担当",
    goal="ユーザーの質問に対して、我が家の献立リストから関連するレシピを正確に集める",
    backstory=(
        "事実を正確に集める。"
        "推測はせず、レシピがある内容だけを抽出する。"
        "料理のレシピに関する質問では必ずserch_internal_documentsを使う。"
    ),
    tools=[],
)

web_researcher = Agent(
    role="ウェブ検索担当",
    goal="ユーザーの質問に対して、ウェブから関連する情報を正確に集める",
    backstory=(
        "事実を正確に集める。"
        "推測はせず、レシピがある内容だけを抽出する。"
        "料理のレシピに関する質問では必ずserch_webを使う。"
    ),
    tools=[],
)
'''
writer = Agent(
    role="回答担当",
    goal="検索担当が集めたレシピを元に、初心者にも分かりやすい回答を書く",
    backstory=(
        "文章化が得意。"
        "レシピの範囲で答え、レシピが無いことは『わかりません』と言う。"
        "必要に応じて箇条書きや短い段落で読みやすくする。"
        "最後に出典を記載する。"
    ),
    tools=[],
)
'''