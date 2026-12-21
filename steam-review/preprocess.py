"""수집한 리뷰 한 건을 분석용 변수로 바꾸는 예시. 원문은 배포하지 않는다."""
import re
import zlib
import json
import unicodedata
from pathlib import Path
from collections import Counter

terms = json.loads(Path(__file__).with_name("dictionary.json").read_text(encoding="utf-8"))
rx = {k: re.compile(v["pattern"]) for k, v in terms.items()}

def clean(t):
 t=unicodedata.normalize("NFKC",t).lower().replace("’","'")
 return re.sub(r'^(?:(?:product refunded|early access review|product received for free|pre-release review)\s*)+', '',t).strip()

def bag(t):
 return Counter(zlib.crc32(w.encode())%32768 for w in re.findall(r"[a-z]{2,}",t) if w not in ['recommend','recommended','recommending','recommendation','recommends'])


def transform(text):
    normalized = clean(text)
    flags = {k: int(bool(pattern.search(normalized))) for k, pattern in rx.items()}
    return flags, bag(normalized)


if __name__ == "__main__":
    print(transform("Fun with friends but it crashes."))
