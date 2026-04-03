from flask import Flask, request, send_file, jsonify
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

# Unsubscribe API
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

# ✅ Download Excel API
@app.route("/download-unsubscribed")
def download_unsubscribed():
    if os.path.exists(FILE_NAME):
        return send_file(FILE_NAME, as_attachment=True)
    else:
        return "<h3>No unsubscribe data found</h3>"

# ✅ View emails in browser (JSON)
@app.route("/view-unsubscribed")
def view_unsubscribed():
    if os.path.exists(FILE_NAME):
        df = pd.read_excel(FILE_NAME)
        return jsonify(df.to_dict(orient="records"))
    else:
        return jsonify([])

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
