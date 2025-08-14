from flask import Flask, request, jsonify
from dotenv import load_dotenv
import os
from langchain_openai import ChatOpenAI
from PIL import Image
import io
import json
import base64
import flask_cors

load_dotenv()
app = Flask(__name__)
flask_cors.CORS(app)

@app.route('/api/compare', methods=['POST'])
def compare_tables():
    # Get images
    image1_file = request.files.get('image1')
    image2_file = request.files.get('image2')
    rows_json = request.form.get('rows')
    if not image1_file or not image2_file or not rows_json:
        return jsonify({'error': 'Missing images or rows'}), 400
    try:
        rows = [row for row in (json.loads(rows_json)) if row.get('name') and row.get('description')]
    except Exception as e:
        return jsonify({'error': 'Invalid rows format'}), 400
    # Load images as bytes
    image1_bytes = image1_file.read()
    image2_bytes = image2_file.read()
    # Encode images to base64
    image1_b64 = base64.b64encode(image1_bytes).decode('utf-8')
    image2_b64 = base64.b64encode(image2_bytes).decode('utf-8')
    # Prepare model input
    mgs = [
        {
            "role": "system",
            "content": [
                {
                    "type": "text",
                    "text": "You are tasked with helping compare and contrast two tables. You will be given two images of tables and a json structure for what the user wants to compare. Output your analysis in a json format."
                }
            ],
        },
        {
            "role": "user",
            "content": [
                {
                    "type": "image_url",
                    "image_url": {
                        "url": f"data:image/png;base64,{image1_b64}"
                    }
                },
                {
                    "type": "image_url",
                    "image_url": {
                        "url": f"data:image/png;base64,{image2_b64}"
                    }
                },
                {
                    "type": "text",
                    "text": f"Compare these two tables using the following fields: {rows}"
                }
            ]
        }
    ]
    # Call your model here
    llm = ChatOpenAI(model="gpt-4.1-mini", temperature=0)
    result = llm.invoke(mgs)
    # Convert AIMessage to serializable dict
    if hasattr(result, 'content'):
        result_serializable = result.content
    else:
        result_serializable = str(result)
    return jsonify({
        'result': result_serializable,
        'received': {
            'rows': rows,
            'image1_size': len(image1_bytes),
            'image2_size': len(image2_bytes)
        }
    })

if __name__ == '__main__':
    app.run(debug=True)
