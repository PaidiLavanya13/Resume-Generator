from flask import Flask, request, jsonify, render_template

app = Flask(__name__)

def build_resume_and_cover(user_data):
    # Safely read data from JSON
    name = user_data.get("name", "Your Name")
    education = user_data.get("education", "").strip()
    experience = user_data.get("experience", "").strip()
    job_role = user_data.get("job_role", "").strip()

    # Simple text resume
    resume = f"""\
{name}
------------------------------
Target Role: {job_role}

Education:
{education}

Experience:
{experience}
"""

    # Simple text cover letter
    cover = f"""\
Dear Hiring Manager,

I am writing to apply for the position of {job_role}. Based on my background:

Education:
{education}

Experience:
{experience}

I believe I would be a strong fit for this role and would welcome the opportunity to discuss how I can contribute to your team.

Sincerely,
{name}
"""

    return resume, cover


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/generate", methods=["POST"])
def generate():
    data = request.get_json() or {}
    print("Received data from form:", data)  # You should see this in the terminal
    resume, cover = build_resume_and_cover(data)
    return jsonify({"resume": resume, "cover_letter": cover})


if __name__ == "__main__":
    app.run(debug=True)
