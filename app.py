from decimal import Decimal, InvalidOperation

from flask import Flask, render_template, request

app = Flask(__name__)
HUNDREDTH = Decimal("0.01")


def read_hours(text, minimum, maximum):
    """Read decimal hours in increments of 0.01."""
    hours = Decimal(text)
    if not hours.is_finite() or not minimum <= hours <= maximum:
        raise ValueError
    if hours % HUNDREDTH != 0:
        raise ValueError
    return hours


def round_up_division(total, per_period):
    """Count a partial session or week as one more."""
    whole_periods, remainder = divmod(total, per_period)
    return int(whole_periods) + (1 if remainder else 0)


def build_plan(total, played, session_length, sessions_per_week):
    """Estimate how many sessions are left and which week contains the last one."""
    remaining = total - played
    # See whether there is a remainder without converting the hours to floats.
    sessions = round_up_division(remaining, session_length)
    weeks = round_up_division(sessions, sessions_per_week)
    return remaining, sessions, weeks


@app.get("/")
def home():
    return render_template("index.html")


@app.route("/calculate", methods=["GET", "POST"])
def calculator():
    fields = {"total": "", "played": "", "session": "", "weekly": ""}
    plan = None
    daily_days = None
    error = None
    if request.method == "POST":
        for name in fields:
            fields[name] = request.form.get(name, "")

        # Validate the same ranges in Python that the form shows in the browser.
        try:
            total = read_hours(fields["total"], HUNDREDTH, 1000)
            played = read_hours(fields["played"] or "0", 0, 1000)
            session_length = read_hours(fields["session"], HUNDREDTH, 24)
            weekly = Decimal(fields["weekly"])
            if not weekly.is_finite() or not 1 <= weekly <= 21 or weekly % 1 != 0:
                raise ValueError
            sessions_per_week = int(weekly)
        except (InvalidOperation, ValueError):
            error = (
                "Use 0.01-hour increments for game hours (up to 1,000) "
                "and session length (0.01 to 24). Enter 1 to 21 sessions per week."
            )
        else:
            if played > total:
                error = "Hours already played must be less than or equal to total game hours."
            else:
                plan = build_plan(total, played, session_length, sessions_per_week)
                # Seven weekly sessions can also be read as one session per day.
                if sessions_per_week == 7:
                    daily_days = plan[1]

    return render_template(
        "game_calculator.html", fields=fields, plan=plan, daily_days=daily_days, error=error
    )


@app.get("/guide")
def guide():
    return render_template("gaming_tips.html")


if __name__ == "__main__":
    app.run(port=5003)
