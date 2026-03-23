import re
import json
import psycopg2
from psycopg2.extras import RealDictCursor
from llama_cpp import Llama

MODEL_PATH = r".Q4_K_M.gguf"

conn = psycopg2.connect(
    host="localhost",
    port=5432,
    database="test",
    user="postgres",
    password=""
)

llm = Llama(
    model_path=MODEL_PATH,
    n_ctx=4096,
    n_threads=0,
    n_gpu_layers=0,
    verbose=False,
)

print("Kết nối PostgreSQL thành công.")
print("Chatbot đã sẵn sàng. Gõ /exit để thoát.\n")


def ask_llm(messages, temperature=0.4, max_tokens=512):
    resp = llm.create_chat_completion(
        messages=messages,
        temperature=temperature,
        top_p=0.9,
        max_tokens=max_tokens,
        stream=False
    )
    return resp["choices"][0]["message"]["content"].strip()


def extract_sql(text):
    m = re.search(r"```sql\s*(.*?)```", text, re.DOTALL | re.IGNORECASE)
    if m:
        return m.group(1).strip()
    return text.strip()


def is_db_question(text):
    text = text.lower()
    keywords = [
        
    ]
    return any(k in text for k in keywords)


def generate_sql(user_text):
    messages = [
        {
            "role": "system",
            "content": """

"""
        },
        {"role": "user", "content": user_text}
    ]
    return extract_sql(ask_llm(messages, temperature=0.1, max_tokens=256))


def run_query(sql):
    with conn.cursor(cursor_factory=RealDictCursor) as cur:
        cur.execute(sql)
        return [dict(r) for r in cur.fetchall()]


def answer_from_data(user_text, rows):
    data_text = json.dumps(rows, ensure_ascii=False, indent=2, default=str)
    messages = [
        {
            "role": "system",
            "content": "Trả lời ngắn gọn bằng tiếng Việt dựa trên dữ liệu. Nếu không có dữ liệu thì nói không tìm thấy."
        },
        {
            "role": "user",
            "content": f"Câu hỏi: {user_text}\nDữ liệu: {data_text}"
        }
    ]
    return ask_llm(messages, temperature=0.5, max_tokens=512)


while True:
    try:
        user = input("Bạn: ").strip()
    except (KeyboardInterrupt, EOFError):
        print("\nTạm biệt!")
        break

    if not user:
        continue
    if user.lower() in ["/exit", "exit", "quit"]:
        print("Tạm biệt!")
        break

    try:
        if not is_db_question(user):
            reply = ask_llm(
                [
                    {
                        "role": "system",
                        "content": "Bạn là trợ lý tiếng Việt thân thiện, trả lời tự nhiên và ngắn gọn."
                    },
                    {"role": "user", "content": user}
                ],
                temperature=0.7,
                max_tokens=256
            )
            print("Trợ lý:", reply, "\n")
            continue

        sql = generate_sql(user)

        if not sql.lower().startswith("select"):
            print("Trợ lý: Tôi chưa tạo được câu truy vấn phù hợp.\n")
            continue

        rows = run_query(sql)
        reply = answer_from_data(user, rows)

        print("SQL:", sql)
        print("Trợ lý:", reply, "\n")

    except Exception as e:
        conn.rollback()
        print("Trợ lý: Có lỗi khi truy vấn dữ liệu.")
        print("Chi tiết lỗi:", e, "\n")