# GameTime

A Flask and Bootstrap 5 app for the CIS 2020 Python capstone. It estimates when you’ll finish a game based on the hours you have left and how often you play.

## Live site

[Open GameTime on Render](https://gametime-cis2020.onrender.com)

## Run locally

Open a terminal in the `GameTime` project folder. Install Python 3.10 or later if needed.

```bash
python -m venv .venv
```

Activate the environment with `source .venv/bin/activate` on macOS or Linux. In Windows PowerShell, use `.venv\Scripts\Activate.ps1`.

```bash
python -m pip install -r requirements.txt
python app.py
```

Open [http://127.0.0.1:5003](http://127.0.0.1:5003) in your browser. Use Ctrl+C in the terminal to stop Flask.

## Pages and files

| URL | Template | Purpose |
| --- | --- | --- |
| `/` | `templates/index.html` | Home page and worked example |
| `/calculate` | `templates/game_calculator.html` | Interactive form and Python result |
| `/guide` | `templates/gaming_tips.html` | Instructions and explanation |

The pages share `templates/base.html` for navigation and the footer. Bootstrap and the custom stylesheet are served from `static/`.

## What this project demonstrates

- Flask validates the submitted hours and play schedule. A blank **Hours already played** field counts as zero.
- Python uses `Decimal` for exact decimal input and `divmod()` to round up any partial session or week.
- Jinja displays the remaining hours, session count, and finish week. With seven weekly sessions, it also shows the number of days assuming one session per day.

## Try it

Enter **22** total hours, **7** already played, **2** hours per session, and **3** sessions per week. The result should be **Week 3**, with **15 hours remaining** and **8 sessions needed**.

For the daily rounding check, enter **0.14** total hours, leave hours already played blank, and enter **0.01** hours per session and **7** sessions per week. At one session per day, the result should show **14 days** and **Week 2**.

## Personal testing

I successfully tested GameTime on my own PC.

## What I learned

This project helped me understand how Flask uses HTML templates, how pages share a common layout, and how Python results are displayed on a website.

## AI assistance

Excerpts from my prompts

> Build three separate beginner-friendly Flask web applications for my CIS 2020 Python capstone.
>
> Rename page1.html to game_calculator.html.
>
> Rename page2.html to gaming_tips.html.
>
> Verify that 0.14 hours at 0.01 hours per day returns exactly 14 days.
>
> Improve the HTML templates by highlighting the active navigation link.

AI generated the initial Flask structure and helped rename the templates, revise the rounding, and highlight the active navigation link.
