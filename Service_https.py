from flask import Flask, jsonify
import ssl

app = Flask(__name__)


@app.route('/')
def hello():
    return jsonify({
        "message": "Service is running with HTTPS!",
        "protocol": "HTTPS",
        "note": "Сертификат самоподписанный, браузер будет ругаться"
    })


@app.route('/health')
def health():
    return jsonify({"status": "ok", "protocol": "HTTPS"})


if __name__ == '__main__':
    # Загрузка SSL сертификата и ключа
    context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    context.load_cert_chain('cert.pem', 'key.pem')

    # Запуск с HTTPS
    app.run(
        host='0.0.0.0',
        port=5000,
        ssl_context=context,
        debug=False
    )
