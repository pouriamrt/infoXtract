from langchain_community.document_loaders import PyMuPDFLoader
from langchain_community.document_loaders.parsers import TesseractBlobParser

async def read_file(file_path):
    loader = PyMuPDFLoader(file_path, extract_tables="markdown", images_inner_format="html-img", images_parser=TesseractBlobParser())
    pages = []
    async for page in loader.alazy_load():
        pages.append(page)
    return pages

if __name__ == "__main__":
    print("Please run main.py to read the file")