from flask import Flask, render_template, request, redirect, url_for
from logic import add_expense, get_all_expenses, get_total

app = Flask(__name__)


@app.route("/", methods=["GET"])
def index():
    """Главная страница: список расходов и общая сумма."""
    return render_template(
        "index.html",
        expenses=get_all_expenses(),
        total=get_total(),
        error=None,
    )


@app.route("/add", methods=["POST"])
def add():
    """Обработка формы добавления расхода."""
    title = request.form.get("title", "")
    amount = request.form.get("amount", "")
    category = request.form.get("category", "")

    try:
        add_expense(title, amount, category)
    except ValueError as e:
        return render_template(
            "index.html",
            expenses=get_all_expenses(),
            total=get_total(),
            error=str(e),
        )

    return redirect(url_for("index"))


@app.route("/health", methods=["GET"])
def health():
    """Технический endpoint для проверки, что приложение запущено."""
    return {"status": "ok"}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
