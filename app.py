from flask import Flask, request
import pandas as pd
import os

app = Flask(__name__)

FILE_NAME = "unsubscribe_list.xlsx"

# Save email to Excel
def save_unsubscribe(email):
    if os.path.exists(FILE_NAME):
        df = pd.read_excel(FILE_NAME)
    else:
        df = pd.DataFrame(columns=["email"])

    if email not in df["email"].values:
        df.loc[len(df)] = [email]
        df.to_excel(FILE_NAME, index=False)

# Unsubscribe route
@app.route("/unsubscribe")
def unsubscribe():
    email = request.args.get("email")

    if not email:
        return "<h3>Invalid request</h3>"

    save_unsubscribe(email)

    return f"""
    <h2>Unsubscribed Successfully</h2>
    <p>{email} will no longer receive emails from AI Innovix.</p>
    """

if __name__ == "__main__":
    app.run(debug=True)
