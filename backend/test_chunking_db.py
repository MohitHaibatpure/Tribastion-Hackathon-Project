import sys
from sqlalchemy.orm import Session
from database import SessionLocal
from models import FileRecord
from services.pii_engine import anonymize_text, count_pii
import json
import time

def test_large_file():
    print("Testing processing on a large payload mimicking the 24MB json...")
    db = SessionLocal()
    file_record = db.query(FileRecord).filter(FileRecord.name == "large_pii_dataset.json").first()
    if not file_record:
        print("Dataset not found in DB.")
        return
        
    print(f"Found record: {file_record.name}, raw path: {file_record.rawFilePath}")
    
    with open(file_record.rawFilePath, "rb") as f:
        content = f.read()
        
    text = content.decode("utf-8", errors="replace")
    print(f"Loaded {len(text)} characters.")
    
    t0 = time.time()
    # Test just 1,000,000 characters to see if chunking works fast enough without OOM
    test_text = text[:1_000_000]
    print("Running anonymize_text on 1M chars...")
    sanitized = anonymize_text(test_text, "masking")
    print(f"Done in {time.time() - t0:.2f}s. Orig len: {len(test_text)}, Sanitized len: {len(sanitized)}")
    
if __name__ == "__main__":
    test_large_file()
