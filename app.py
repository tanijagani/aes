from flask import Flask, render_template, request, redirect, url_for
from aes_utils import encrypt, decrypt

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/tool', methods=['GET', 'POST'])
def encrypt_decrypt():
    result = ""
    if request.method == "POST":
        text = request.form.get("text", "")
        key = request.form.get("key", "")
        action = request.form.get("action")

        try:
            if action == "encrypt":
                result = encrypt(text, key)
            elif action == "decrypt":
                result = decrypt(text, key)
        except Exception as e:
            result = f"Error: {e}"

    return render_template('encrypt_decrypt.html', result=result)

if __name__ == '__main__':
    app.run(debug=True)
