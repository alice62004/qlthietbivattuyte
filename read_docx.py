import docx
import sys

def read_docx_to_file(file_path, output_path):
    try:
        doc = docx.Document(file_path)
        full_text = []
        for para in doc.paragraphs:
            full_text.append(para.text)
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write('\n'.join(full_text))
        return True
    except Exception as e:
        print(str(e))
        return False

if __name__ == '__main__':
    if len(sys.argv) > 2:
        read_docx_to_file(sys.argv[1], sys.argv[2])
    else:
        print("Provide input and output file paths")
