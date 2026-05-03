from flask import Flask
app=Flask(__name__)
FLAG=open("/flag.txt").read().strip()

@app.route("/job/build/lastSuccessfulBuild/artifact/out.txt")
def art(): return FLAG
@app.route("/")
def home(): return "Jenkins-like — /job/build/lastSuccessfulBuild/artifact/out.txt is anon-readable"
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80)
