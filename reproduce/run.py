"""공개용 SQLite 검증 예제. 메모리에서만 실행한다."""
from pathlib import Path
import sqlite3

db = sqlite3.connect(":memory:")
db.executescript("""
CREATE TABLE events(member INTEGER, arm TEXT, session INTEGER, t INTEGER, kind TEXT);
-- A의 두 번째 회원은 이후 세션에서만 클릭한다.
INSERT INTO events VALUES
(1,'A',1,1,'view'),(1,'A',1,2,'start'),(1,'A',1,3,'start'),
(2,'A',1,1,'view'),(2,'A',2,3,'view'),(2,'A',2,4,'start'),
(3,'B',1,1,'view'),(3,'B',1,2,'start'),
(4,'B',1,1,'view'),(4,'B',1,2,'start'),(5,'B',1,1,'start');
""")
query = Path(__file__).with_name("metric.sql").read_text(encoding="utf-8")
rows = db.execute(query).fetchall()
assert rows == [("A", 50.0), ("B", 100.0)]
print("가상 이벤트만 사용 · 실제 실험 결과 없음")
title = "합성 테스트 전용 · 첫 세션 클릭률 (%)"
# 이 실행에서 계산한 두 값만 같은 축에 표시한다.
from pathlib import Path

out = Path(__file__).parent
svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="760" height="190" viewBox="0 0 760 190">',
       '<rect width="760" height="190" fill="#F1F6FB"/>',
       f'<g font-family="sans-serif" font-size="18" fill="#163454"><text x="24" y="36">{title}</text>']
for i, (label, value) in enumerate(rows):
    y = 62 + 56 * i
    width = 370 * value / max(v for _, v in rows)
    print(f"{label}: {value:,.2f}")
    svg.append(f'<text x="24" y="{y+22}">{label}</text>'
               f'<rect x="194" y="{y}" width="{width:.2f}" height="30" rx="4" fill="{["#567092", "#007A71"][i]}"/>'
               f'<text x="{210+width:.2f}" y="{y+22}">{value:,.2f}</text>')
(out / "comparison.svg").write_text("\n".join(svg + ["</g></svg>"]), encoding="utf-8")
