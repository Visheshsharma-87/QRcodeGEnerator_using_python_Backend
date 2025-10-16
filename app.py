from flask import Flask, render_template, request
import qrcode
import io
import base64

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    qr_code_base64 = None
    if request.method == 'POST':
        data = request.form['data']
        qr = qrcode.QRCode(box_size=10, border=5)
        qr.add_data(data)
        qr.make(fit=True)
        img = qr.make_image(fill='black', back_color='white')

        buffer = io.BytesIO()
        img.save(buffer, format="PNG")
        qr_code_base64 = base64.b64encode(buffer.getvalue()).decode()

    return render_template("index.html", qr_code_base64=qr_code_base64)

if __name__ == "__main__":
    app.run(debug=True)
