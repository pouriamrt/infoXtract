from config import Config
from infoXtract.extract_values import extract_values
from tqdm import tqdm
from pathlib import Path
import warnings
import logging

warnings.filterwarnings("ignore")
logging.getLogger().setLevel(logging.ERROR)

config = Config()

def main():
    papers = Path(config.paper_dir).glob("*.pdf")
    papers = list(papers)
    
    for paper in tqdm(papers, desc="Processing PDFs", total=len(papers)):
        extract_values(paper.name.replace(".pdf", ""))

if __name__ == "__main__":
    main()
    print("Done")
