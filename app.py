from flask import Flask, request, jsonify, render_template

app = Flask(__name__)

def build_resume_and_cover(user_data):
    name = user_data.get("name","").strip()
    education = user_data.get("education","").strip()
    experience = user_data.get("experience","").strip()
    job_role = user_data.get("job_role","").strip()

    resume = f"""
{name}
----------------------------
Target Role: {job_role}

EDUCATION:
{education}

EXPERIENCE:
{experience}
"""

    cover = f"""
Cover Letter:

Dear Hiring Manager,

I am applying for the role of {job_role}.
My education and experience include:

Education: {education}
Experience: {experience}

I believe I would be a strong match for this position.

Best Regards,
{name}
"""

    return resume, cover


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/generate", methods=["POST"])
def generate():
    data = request.get_json() or {}
    print("\n📩 Received Data:", data)
    resume, cover = build_resume_and_cover(data)

    return jsonify({"resume": resume, "cover_letter": cover})


if __name__ == "__main__":
    app.run(debug=True)
