from flask import Flask, jsonify
import random, gzip, base64, urllib.parse


app = Flask(__name__)


def otp_encrypt(message):
pt_bytes = message.encode('utf-8')
key_bytes = [random.getrandbits(8) for _ in pt_bytes]
ct_bytes = [b ^ k for b, k in zip(pt_bytes, key_bytes)]


gzipped = gzip.compress(bytes(ct_bytes))


a85 = base64.a85encode(gzipped).decode('ascii')


b64 = base64.b64encode(a85.encode('ascii'))
url2 = urllib.parse.quote(urllib.parse.quote(b64.decode('ascii'), safe=''), safe='')


key_hex = ' '.join(f'{k:02x}' for k in key_bytes)
return url2, key_hex


@app.route('/api/get_message')
def get_message():
message = 'Hello World'
final_obfuscated, otp_key_hex = otp_encrypt(message)
return jsonify({'final_obfuscated': final_obfuscated, 'otp_key_hex': otp_key_hex})


if __name__ == '__main__':
app.run(host='0.0.0.0', port=5000)
