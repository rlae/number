from flask import Flask, render_template, request
import random
import time
import json
import os

app = Flask(__name__)

RANK_FILE = "ranking.json"
start_time = 0

def load_ranking():
    if not os.path.exists(RANK_FILE):
        return []
    with open(RANK_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def save_ranking(ranking):
    with open(RANK_FILE, "w", encoding="utf-8") as f:
        json.dump(ranking, f, ensure_ascii=False, indent=2)

@app.route("/")
def index():
    global start_time
    numbers = list(range(1, 11))
    random.shuffle(numbers)
    start_time = time.time()
    return render_template("index.html", numbers=numbers)

@app.route("/result", methods=["POST"])
def result():
    end_time = time.time()
    time_taken = round(end_time - start_time, 2)

    name = request.form.get("name", "익명")

    ranking = load_ranking()
    ranking.append({
        "name": name,
        "time": time_taken
    })

    # 시간 기준 오름차순 정렬
    ranking.sort(key=lambda x: x["time"])

    # 상위 5개만 저장
    ranking = ranking[:5]
    save_ranking(ranking)

    return render_template(
        "result.html",
        time=time_taken,
        ranking=ranking
    )

if __name__ == "__main__":
    app.run(debug=True)
