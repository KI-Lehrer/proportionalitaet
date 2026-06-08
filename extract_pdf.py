import PyPDF2
import os

def extract_pdf_text(pdf_path, txt_path):
    print(f"Extracting {pdf_path} to {txt_path}...")
    if not os.path.exists(pdf_path):
        print(f"Error: {pdf_path} does not exist.")
        return
    
    with open(pdf_path, 'rb') as pdf_file:
        reader = PyPDF2.PdfReader(pdf_file)
        text = []
        for i, page in enumerate(reader.pages):
            text.append(f"--- Page {i+1} ---")
            page_text = page.extract_text()
            if page_text:
                text.append(page_text)
            else:
                text.append("[No text found on this page]")
        
        with open(txt_path, 'w', encoding='utf-8') as txt_file:
            txt_file.write('\n'.join(text))
    print("Done!")

if __name__ == "__main__":
    extract_pdf_text("MA_ZH_5KL_Handbuch_Proportionalität_S.263-270 Kopie.pdf", "handbuch_text.txt")
    extract_pdf_text("proportionalität.pdf", "proportionalitaet_pdf_text.txt")
