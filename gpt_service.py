import requests
from config import MODEL_NAME, OLLAMA_URL


def ask_ai(question):

    if not question.strip():
        return "❌ Vui lòng nhập câu hỏi."

    payload = {
        "model": MODEL_NAME,
        "prompt": question,
        "stream": False
    }

    try:

        response = requests.post(
            OLLAMA_URL,
            json=payload,
            timeout=120
        )

        response.raise_for_status()

        result = response.json()

        answer = result.get("response", "").strip()

        if answer == "":
            return "❌ AI không trả về kết quả."

        return answer

    except requests.exceptions.ConnectionError:
        return "❌ Không thể kết nối đến Ollama.\n\nHãy mở Ollama trước khi sử dụng."

    except requests.exceptions.Timeout:
        return "❌ AI phản hồi quá lâu."

    except requests.exceptions.HTTPError as e:
        return f"❌ HTTP Error: {e}"

    except Exception as e:
        return f"❌ Lỗi hệ thống:\n{e}"