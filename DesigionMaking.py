from langchain_core.prompts import PromptTemplate
from Weather import getWeather
from Llm import openrouterLlm


def generalAnswer(question: str) -> str:
    neuro = openrouterLlm()

    prompt = PromptTemplate(
        input_variables=["question"],
        template="""
        Ты - отзывчивый ассистент. Отвечай на вопрос пользователя точно, ёмко и дружелюбно. 

        Вопрос: {question}
        Ответ:
""",
    )
    message = prompt.format(question=question)
    response = neuro.invoke(message)
    return response.content.strip()


def choiseCorrectFunction(question: str) -> str:
    neuro = openrouterLlm()

    prompt = PromptTemplate(
        input_variables=["question"],
        template="""
        Ты должен внимательно проанализировать запрос пользователя и определить, к какой категории он относится.
        Доступные категории:
        - "weather" - если в запросе говорится о погоде, прогнозе погоды, осадках, температуре и т.д.
        - "general" - если запрос не подходит ни под одну из других категорий.

        В ответе ты должен указать ТОЛЬКО название категории ("weather", "general").

        Пример:
        Запрос: "Какой прогноз на сегодня в Санкт-Петербурге?", ответ: weather
        Запрос: "Будут ли осадки в Нью-Йорке?", ответ: weather
        Запрос: "Напиши рецепт шарлотки", ответ: general
        Запрос: "Что такое логарифм?", ответ: general

        Запрос пользователя: {question}

        Ответ:
""",
    )

    message = prompt.format(question=question)
    response = neuro.invoke(message)
    category = response.content.strip()
    return category


def execution(category: str, question: str):
    if category == "weather":
        return getWeather(question)
    if category == "general":
        return generalAnswer(question)
