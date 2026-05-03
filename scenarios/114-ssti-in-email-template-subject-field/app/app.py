from flask import Flask, request, render_template_string
app=Flask(__name__)

@app.route("/send", methods=["POST"])
def send():
    subj = request.form.get("subject","Welcome")
    return render_template_string("Subject: " + subj)

@app.route("/")
def home(): return "POST /send subject=...; renders subject through Jinja2"
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80)
