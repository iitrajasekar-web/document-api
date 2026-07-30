import os
from datetime import datetime, timedelta

from apscheduler.schedulers.background import BackgroundScheduler


UPLOAD_FOLDER = "app/uploads"


# ==========================
# Delete Old Files
# ==========================

def delete_old_files():

    if not os.path.exists(UPLOAD_FOLDER):
        return


    current_time = datetime.now()


    for filename in os.listdir(UPLOAD_FOLDER):

        file_path = os.path.join(
            UPLOAD_FOLDER,
            filename
        )


        file_time = datetime.fromtimestamp(
            os.path.getmtime(file_path)
        )


        # Delete files older than 30 days

        if current_time - file_time > timedelta(days=30):

            os.remove(file_path)

            print(
                f"Deleted old file: {filename}"
            )



# ==========================
# Scheduler Setup
# ==========================

scheduler = BackgroundScheduler()


def start_scheduler():

    scheduler.add_job(
        delete_old_files,
        "interval",
        days=1
    )


    scheduler.start()

    print(
        "Scheduler started"
    )