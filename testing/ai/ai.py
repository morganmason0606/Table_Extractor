from langchain_openai import ChatOpenAI

from dotenv import load_dotenv
load_dotenv()

import base64
import sys
import json

import tkinter as tk
from tkinter import filedialog



def encode_image(image_path):
    with open(image_path, "rb") as image_file:
        return base64.b64encode(image_file.read()).decode("utf-8")

def make_msg(image_data, type):
    return  {
        "role": "user",
        "content": [
            {
                "type": "text",
                # "text": "Extract the table in this image. The image is of a single table, all information should be relevant. Output in a json format- as a list of each row: [{'col1':val11, 'col2':val12}, {'col1':val21, 'col2':val22}]",
                "text": """You are a professional data extractor. Given an image of a table, your task is to convert it into clean JSON. Rely on the spacing and location of text to determine where on the table it belongs.

Format requirements:
- The output must be a **JSON object** with a single key: `"table"`.
- The value for `"table"` must be an **array of objects**, where each object represents one row of the table./
    - Each row should be an object with 'column:cell-value' attributes
    - Each key in the row objects must exactly match the column header text
- **Do not include any other keys or metadata. Do not use labels like "data", "memo items", or "result". Only use "table" as the top-level key.**
- **Do not wrap the output in Markdown or code blocks. Output only valid JSON.**

Now extract the table from the image.
"""
            },
            {
                "type": "image",
                "source_type": "base64",
                "data": image_data,
                "mime_type": f"image/{type}",
            },
        ],
    }

def main(): 
    root = tk.Tk()
    root.withdraw()

    file_path = filedialog.askopenfilename(filetypes=[
        ("image files", "*.jpg *.png")
    ])

    if not file_path: 
        print('no file selected')
        return

    ftype = file_path.split(".")[-1]
    fname = ".".join(file_path.split("/")[-1].split(".")[:-1])
    print(file_path, fname, ftype)
    assert ftype in ("jpg", "png"), "type error, should be jpg or png"

    model = ChatOpenAI(model="gpt-4.1-mini").with_structured_output(method="json_mode")
    print('making request')
    resp = model.invoke([
        make_msg(
            encode_image(file_path), 
            file_path.split(".")[-1]
        )
    ])
    dest = f"{fname}.json"
    print('writing to ', dest)
    with open(dest, "w") as f:
        json.dump(resp,f)



if __name__ == "__main__":
    main()