from flask import Flask, render_template, send_file
from report_generator import generate_pdf
import threading
import schedule
import time

app = Flask(__name__)

generated_file = None


@app.route("/")
def home():
    return render_template("index.html")


def background_task():
    global generated_file

    generated_file = generate_pdf()

def scheduled_report():
    print("Generating scheduled report...")
    generate_pdf()


def run_scheduler():
    while True:
        schedule.run_pending()
        time.sleep(60)


@app.route("/generate")
def generate():

    thread = threading.Thread(
        target=background_task
    )

    thread.start()

    return """
    PDF generation started in background.
    Refresh after a few seconds and click Download.
    """


@app.route("/download")
def download():

    global generated_file

    if generated_file:
        return send_file(
            generated_file,
            as_attachment=True
        )

    return "PDF not generated yet."

schedule.every().day.at("09:00").do(scheduled_report)


if __name__ == "__main__":

    scheduler_thread = threading.Thread(
        target=run_scheduler,
        daemon=True
    )

    scheduler_thread.start()

    app.run(debug=True)