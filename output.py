import pandas as pd
import datetime

banned_words = ["guaranteed", "assured returns", "risk-free", "double your money"]

def validate_mobile(mobile):
    mobile = str(mobile)
    return len(mobile) == 10 and mobile.isdigit()

def validate_schedule(schedule):
    try:
        schedule_time = datetime.datetime.strptime(schedule, "%Y-%m-%d %H:%M")
        return schedule_time > datetime.datetime.now()
    except:
        return False

def classify_message(message):
    msg = message.lower()

    for word in banned_words:
        if word in msg:
            return "Rejected"

    if "return" in msg or "profit" in msg:
        return "Requires Review"

    return "Approved"


df = pd.read_csv("messages.csv")

for index,row in df.iterrows():

    if row["status"] not in ["Pending",""]:
        continue

    if not validate_mobile(row["mobile"]):
        df.at[index,"status"] = "Invalid"
        continue

    if not validate_schedule(row["schedule"]):
        df.at[index,"status"] = "Invalid"
        continue

    compliance = classify_message(row["message"])

    df.at[index,"compliance_flag"] = compliance

    if compliance == "Approved":
        df.at[index,"status"] = "Scheduled"
    else:
        df.at[index,"status"] = "Blocked"


df.to_csv("output.csv",index=False)

print("Workflow finished successfully")