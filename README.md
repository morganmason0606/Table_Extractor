This is a project exploring using OCR tools and AI tools to extract tables from pdfs
- the ocr of choice is [tesseract ocr](https://github.com/tesseract-ocr/tesseract); installation instructions can be found on the link



setup
- install tesseract ocr
- use `/environment.yml` to set up a conda environment
- set up `/.env` with an openai api key
- run `npm i` in `/`
- run `npm i` in `/table_compare`
- set up `/table_compare/backend/.env` with an openai api key


running
- jupyter notebooks explore different ways to extract tables
- `/table_compare` contains a web page to extract tables 