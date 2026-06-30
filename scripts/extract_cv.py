import os
import sys
import pdfplumber

def extract_cv(pdf_path, output_path=None):
    if not os.path.exists(pdf_path):
        print(f"Error: CV file not found at {pdf_path}")
        return False
    
    print(f"Extracting text from: {pdf_path} ...")
    try:
        with pdfplumber.open(pdf_path) as pdf:
            text = ""
            for i, page in enumerate(pdf.pages):
                page_text = page.extract_text()
                if page_text:
                    text += f"\n--- PAGE {i+1} ---\n" + page_text
        
        if not output_path:
            output_path = os.path.splitext(pdf_path)[0] + "_extracted.txt"
            
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(text)
            
        print(f"Successfully extracted {len(text)} characters to: {output_path}")
        return True
    except Exception as e:
        print(f"Error extracting text from PDF: {e}")
        return False

if __name__ == "__main__":
    pdf_in = "data/cv_original.pdf"
    txt_out = "data/extracted_cv.txt"
    
    if len(sys.argv) > 1:
        pdf_in = sys.argv[1]
    if len(sys.argv) > 2:
        txt_out = sys.argv[2]
        
    extract_cv(pdf_in, txt_out)
