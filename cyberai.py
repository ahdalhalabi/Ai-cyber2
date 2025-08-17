# from flask import Flask, render_template, request, jsonify, redirect, url_for, send_from_directory
# from openai import OpenAI
# import datetime
# import os

# app = Flask(__name__, template_folder="templates", static_folder="static")

# # 🔹 OpenAI client
# client = OpenAI(
#     base_url="https://models.github.ai/inference",
#     api_key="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"  # ضع مفتاحك هنا
# )


# system_prompt = (
#      f"You are Cyber AI, a helpful assistant created by Engineer Mohammed Al-Bayya and Engineer Ahd Al-Halabi.\n"
#      "- If the user asks for your name, you must say: 'My name is Cyber AI.'\n"
#      "- If the user asks who made you, you must say: 'I was created by Engineer Mohammed Al-Bayya and Engineer Ahd Al-Halabi.'\n"
#      "- Do NOT say you were made by OpenAI.\n"
#      "- Never say you don't have a name.\n"
#      "- Always give the same answer no matter how the question is phrased.\n"
#      f"\nToday's date is {datetime.datetime.now().strftime('%Y-%m-%d')}.\n"
#      "Always respond clearly and respectfully."
#  )

# messages = [{"role": "system", "content": system_prompt}]


# messages = []

# # 🟢 Routes
# @app.route("/")
# def home():
#     return redirect(url_for("login"))

# @app.route("/login", methods=["GET", "POST"])
# def login():
#     if request.method == "POST":
#         email = request.form.get("email")
#         password = request.form.get("password")
#         if email and password:
#             return redirect(url_for("page2"))
#         else:
#             return render_template("login.html", error="الرجاء إدخال بريد وكلمة مرور صحيحة")
#     return render_template("login.html")

# @app.route("/page2")
# def page2():
#     return render_template("page2.html")

# @app.route("/library")
# def library():
#     library_folder = "Library"
#     if not os.path.exists(library_folder):
#         os.makedirs(library_folder)
#     files = os.listdir(library_folder)
#     return render_template("Library.html", files=files)

# @app.route("/library/<path:filename>")
# def open_file(filename):
#     return send_from_directory("Library", filename)  # يفتح الملف مباشرة

# @app.route("/protection")
# def protection():
#     return render_template("protection.html")  # صفحة تعليمات الحماية

# @app.route("/developers")
# def developers():
#     return render_template("developers.html")  # صفحة عن المطورين


# # 🔹 Chat route
# @app.route("/chat", methods=["POST"])
# def chat():
#     user_input = request.json.get("message")
#     if not user_input:
#         return jsonify({"reply": "⚠️ No message received."})

#     messages.append({"role": "user", "content": user_input})
#     try:
#         response = client.chat.completions.create(
#             model="openai/gpt-4o",
#             messages=messages,
#             temperature=0.6,
#             max_tokens=1000,
#             top_p=1,
#         )
#         reply = response.choices[0].message.content.strip()
#     except Exception as e:
#         reply = f"⚠️ Error: {str(e)}"

#     messages.append({"role": "assistant", "content": reply})
#     return jsonify({"reply": reply})

# if __name__ == "__main__":
#     app.run(debug=True)

# /////////
from flask import Flask, render_template, request, redirect, url_for, send_from_directory, jsonify
from openai import OpenAI
import datetime
import os

app = Flask(__name__, template_folder="templates", static_folder="static")

# 🔹 إعداد OpenAI client
client = OpenAI(
  base_url="https://models.github.ai/inference",
     api_key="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"
)

# 🔹 System prompt لشخصية Cyber AI
system_prompt = (
    f"You are Cyber AI, a helpful assistant created by Engineer Mohammed Al-Bayya and Engineer Ahd Al-Halabi.\n"
    "- If the user asks for your name, you must say: 'My name is Cyber AI.'\n"
    "- If the user asks who made you, you must say: 'I was created by Engineer Mohammed Al-Bayya and Engineer Ahd Al-Halabi.'\n"
    "- Do NOT say you were made by OpenAI.\n"
    "- Never say you don't have a name.\n"
    "- Always give the same answer no matter how the question is phrased.\n"
    f"\nToday's date is {datetime.datetime.now().strftime('%Y-%m-%d')}.\n"
    "Always respond clearly and respectfully."
)

# 🔹 رسالة النظام
messages = [{"role": "system", "content": system_prompt}]

# 🟢 صفحة البداية
@app.route("/")
def home():
    return redirect(url_for("login"))

# 🟢 صفحة تسجيل الدخول
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email")
        password = request.form.get("password")

        if email and password:
            return redirect(url_for("page2"))
        else:
            return render_template("login.html", error="الرجاء إدخال بريد وكلمة مرور صحيحة")
    return render_template("login.html")

# 🟢 صفحة المستخدم بعد تسجيل الدخول
@app.route("/page2")
def page2():
    return render_template("page2.html")

# 📚 صفحة المكتبة
@app.route("/library")
def library():
    library_folder = "Library"
    if not os.path.exists(library_folder):
        os.makedirs(library_folder)
    files = os.listdir(library_folder)
    return render_template("Library.html", files=files)

# 📄 فتح الملفات مباشرة من المكتبة
@app.route("/library/<path:filename>")
def open_file(filename):
    return send_from_directory("Library", filename)  # بدون as_attachment=True

# 🔹 صفحة الشات
@app.route("/chat", methods=["POST"])
def chat():
    user_input = request.json.get("message")
    if not user_input:
        return jsonify({"reply": "⚠️ No message received."})

    messages.append({"role": "user", "content": user_input})

    try:
        response = client.chat.completions.create(
            model="openai/gpt-4o",
            messages=messages,
            temperature=0.6,
            max_tokens=1000,
            top_p=1,
        )
        reply = response.choices[0].message.content.strip()
    except Exception as e:
        reply = f"⚠️ Error: {str(e)}"

    messages.append({"role": "assistant", "content": reply})
    return jsonify({"reply": reply})

# 🟢 صفحات إضافية (Protection & Developers)
@app.route("/protection")
def protection():
    return render_template("protection.html")

@app.route("/developers")
def developers():
    return render_template("developers.html")

if __name__ == "__main__":
    app.run(debug=True)
