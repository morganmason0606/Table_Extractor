from flask import Flask, request, jsonify

import base64
import io

import extract

app = Flask(__name__)
from flask_cors import CORS
CORS(app)

extractor = extract.Extractor()

@app.route("/api/image-extract-table", methods=["POST"])
def image_extract_table():
    data = request.json
    if not data or 'image' not in data: 
        return jsonify({"error": "No image"}), 400
    
    image_data_url = data['image']
    try: 
        header, encoded_data = image_data_url.split(",", 1)
    except ValueError: 
        return jsonify({"error": "invalid format"}),400
    
    try:
        decoded_bytes = base64.b64decode(encoded_data)
    except base64.binascii.Error as e: 
        return jsonify({"error": f"b64 decoding error: {str(e)}"}), 400

    image_bytes_io = io.BytesIO(decoded_bytes)
    dest = extractor.extract_image(image_bytes_io)
    
    print(dest)
    return jsonify({"success":f"saved to xlsx: {dest}"}), 200

if __name__ == "__main__":
    app.run(debug=True)