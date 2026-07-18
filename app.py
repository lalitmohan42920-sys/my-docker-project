from flask import Flask
import os

app = Flask(__name__)

@app.route('/')
def home():
    return """
    <html>
        <head>
            <title>Dockerized App</title>
            <style>
                body { font-family: Arial, sans-serif; text-align: center; margin-top: 50px; background-color: #f4f6f9; }
                .contaier { background: white; padding: 30px; border-radius: 10px; display: inline-block; box-shadow: 0px 4px 10px rgba(0,0,0,0.1); }
                h1 { color: #0f62fe; }
                p { color: #525252; font-size: 18px; }
            </style>
        </head>
        <body>
            <div class="container">
                <h1>Dockerized Web App Successfully Running!</h1>
                <p>Agla step: Ise GitHub aur IBM Cloud par deploy karna hai.</p>
            </div>
        </body>
    </html> 
    """

if __name__== "_main_":
    # IBM Cloud dynamic port use karta hai, isliye port environment variable se uthana zaroori hai
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)