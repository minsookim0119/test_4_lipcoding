from datetime import date

from flask import Flask, jsonify, render_template, request

from saju import calculate_saju, calculate_zodiac

app = Flask(__name__)


@app.route("/health")
def health():
    return jsonify(status="ok")


@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    if request.method == "POST":
        birth_date_str = request.form.get("birth_date", "")
        birth_hour_str = request.form.get("birth_hour", "")
        birth_minute_str = request.form.get("birth_minute", "")
        try:
            birth_date = date.fromisoformat(birth_date_str)
        except ValueError:
            return render_template("index.html", result=None, error="생년월일을 올바르게 입력해주세요.")

        birth_hour = None
        if birth_hour_str != "":
            try:
                birth_hour = int(birth_hour_str)
                if not (0 <= birth_hour <= 23):
                    birth_hour = None
            except ValueError:
                birth_hour = None

        birth_minute = None
        if birth_minute_str != "":
            try:
                birth_minute = int(birth_minute_str)
                if not (0 <= birth_minute <= 59):
                    birth_minute = None
            except ValueError:
                birth_minute = None

        saju = calculate_saju(birth_date, birth_hour)
        zodiac_name, zodiac_blurb = calculate_zodiac(birth_date)

        birth_time_text = None
        if birth_hour is not None:
            minute_text = birth_minute if birth_minute is not None else 0
            birth_time_text = f"{birth_hour:02d}시 {minute_text:02d}분"

        result = {
            "saju": saju,
            "zodiac_name": zodiac_name,
            "zodiac_blurb": zodiac_blurb,
            "birth_date": birth_date.isoformat(),
            "birth_time_text": birth_time_text,
        }

    return render_template("index.html", result=result, error=None)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
