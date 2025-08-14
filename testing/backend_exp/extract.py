from img2table.document import Image
from img2table.ocr import TesseractOCR
import io
from datetime import datetime
import logging

class Extractor():
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        logging.basicConfig(filename="extrater.log", level=logging.INFO)
        logging.basicConfig(format="%(asctime)s\t:\t%(message)s")
        self.ocr = TesseractOCR()
        self.logger.info("Started")

    def extract_image(self, bytes: io.BytesIO):
        
        with open("./test_img.png", "wb") as f: 
            f.write(bytes.getvalue())
        img = Image(src=bytes)
        extracted_tables = img.extract_tables(
            ocr=self.ocr, 
            implicit_columns=True, 
            implicit_rows=True, 
            borderless_tables=True
        )
        
        dest = datetime.now().__str__()+".xlsx"
        self.logger.info(f"found {len(extracted_tables)} tables")
        img.to_xlsx(
            dest=dest, 
            ocr=self.ocr, 
            implicit_columns=True, 
            implicit_rows=True, 
            borderless_tables=True
        )
        return dest