import os
from typing import Dict, Any
import requests
from langchain_core.prompts import PromptTemplate
from Llm import openrouterLlm


def getWeather(question: str) -> str:
    neuro = openrouterLlm()
    city_prompt = PromptTemplate(
        input_variables=["question"],
        template="Из запроса пользователя получи ТОЛЬКО название города. Запрос: {question}. Название города:"
    )
    city_message = city_prompt.format(question=question)
    city_response = neuro.invoke(city_message)
    city = city_response.content.strip()

    apiKey = os.getenv("WEATHER_API_KEY")
    url = "https://api.weatherstack.com/current"
    params = {"access_key": apiKey, "query": city, "units": "m"}

    try:
        response = requests.get(url, params=params)
        weather_data = response.json()

        if 'error' in weather_data:
            return f"Ошибка получения погоды: {weather_data['error']['info']}"

        current = weather_data["current"]
        location = weather_data["location"]

        # 3. Формируем ответ
        answer_prompt = PromptTemplate(
            input_variables=["city", "localtime", "temperature", "windSpeed", "pressure", "humidity", "cloudcover",
                             "userQuestion"],
            template="""
            На основе данных о погоде ответь на вопрос пользователя.
            Данные:
            Город: {city}
            Время: {localtime}
            Температура: {temperature}°C
            Ветер: {windSpeed} м/с
            Давление: {pressure} гПа
            Влажность: {humidity}%
            Облачность: {cloudcover}%

            Вопрос: {userQuestion}

            Ответ:
            """
        )

        answer_message = answer_prompt.format(
            city=location["name"],
            localtime=location["localtime"],
            temperature=current["temperature"],
            windSpeed=current["wind_speed"],
            pressure=current["pressure"],
            humidity=current["humidity"],
            cloudcover=current["cloudcover"],
            userQuestion=question
        )

        answer_response = neuro.invoke(answer_message)
        return answer_response.content.strip()

    except Exception as e:
        return f"Ошибка при получении погоды: {str(e)}"