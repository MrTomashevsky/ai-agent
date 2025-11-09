# ИИ-агент

Проект ИИ-агента, который также может дать информацию о погоде.

Чтобы запустить ИИ-агента, нужно сделать следующие шаги:

### 1. Установка требуемых программ

Нужно установить docker-compose и python.

Пример для Arch Linux:
```bash
sudo pacman -S docker python docker-compose
```

### 2. Настроить файл .env

Требуемый вид для файла .env:

```ini
OPENROUTER_API_KEY=ваш_ключ
WEATHER_API_KEY=ваш_ключ
FLASK_SECRET_KEY=ваш_ключ
```

OPENROUTER_API_KEY нужен, если вы используете llm по API, если llm локальная - можете не писать.

### 3. Выбрать LLM

Можно воспользоваться уже созданным docker-compose.yml, который поднимет ollama и в него загрузит llm (по умолчанию, llama3.2:3b):

```bash
docker-compose up -d
docker exec ollama bash -c "ollama serve & sleep 10 && ollama pull llama3.2:3b && wait"

# после завершения работы с агентом
docker-compose down
```

Если вы хотите использовать другую локальную llm, помимо команд сверху отредактируйте файл Llm.py, например, следующим образом:

```python
from langchain_openai import ChatOpenAI
from langchain_community.chat_models import ChatOllama
from dotenv import load_dotenv

load_dotenv()


def openrouterLlm():
    return ChatOllama(
        model="qwen2.5:3b",
        base_url="http://localhost:11434"
    )
```


Если вы используете llm по API-ключу, отредактируйте файл Llm.py, например, следующим образом:

```python
from langchain_openai import ChatOpenAI
from langchain_community.chat_models import ChatOllama
from dotenv import load_dotenv

load_dotenv()

def openrouterLlm():
    return ChatOpenAI(
        model="deepseek/deepseek-chat-v3.1",
        apiKey=os.getenv("OPENROUTER_API_KEY"),
        baseUrl="https://openrouter.ai/api/v1",
        temperature=0,
    )
```

### 4. Установка python-зависимостей

Создайте виртуальное окружение Python и установите все необходимые зависимости:

```bash
python -m venv .venv
.venv/bin/pip install -r requirements.txt
```

### 5. Запуск

```bash
.venv/bin/python main.py
```

На порту 5000 вашего компьютера откроется веб-интерфейс агента (откройте http://localhost:5000 в браузере).


