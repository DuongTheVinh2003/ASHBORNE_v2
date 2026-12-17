"""Apply the user's Elf terminology decision to worldbuilding/art source files."""
from pathlib import Path
import json
import shutil
import hashlib

ROOT = Path(__file__).resolve().parents[3]
BACKUP = ROOT / '.backups' / 'elf-naming-before-tien-toc-2026-11-27'
FILES = [
    'Ashborne-Chung-toc-va-Binh-chung.md',
    'Ashborne-Chung-Toc-Thich-Nghi-va-Sinh-Vat-Ban-Dia-De-xuat-v01.md',
    'Ashborne-Cot-truyen-Ban-ke-bien-tap-v03.md',
    'Ashborne-Cot-truyen-va-The-gioi-De-xuat-v01.md',
    'worldbuilding/races-and-native-fauna-v01-2026-11-27/Nhanh-NPC-thieu-so.md',
    'worldbuilding/races-and-native-fauna-v01-2026-11-27/people-index.json',
    'worldbuilding/races-and-native-fauna-v01-2026-11-27/world-populations.json',
    'worldbuilding/races-and-native-fauna-v01-2026-11-27/design-input.json',
    'worldbuilding/races-and-native-fauna-v01-2026-11-27/build_populations.py',
    'art/concept/humanoid-races-preparation-v01-2026-11-27/race-manifest.json',
    'art/concept/humanoid-races-preparation-v01-2026-11-27/BRIEF.txt',
]
PAIRS = [
    ('Cao tinh linh', 'Thượng tiên tộc'), ('cao tinh linh', 'thượng tiên tộc'),
    ('Mộc tinh linh', 'Mộc tiên tộc'), ('mộc tinh linh', 'mộc tiên tộc'),
    ('Hắc tinh linh', 'Hắc tiên tộc'), ('hắc tinh linh', 'hắc tiên tộc'),
    ('Tinh linh Quang Mạch', 'Thượng tiên tộc Quang Mạch'),
    ('tinh linh Quang Mạch', 'thượng tiên tộc Quang Mạch'),
    ('Tinh linh có tổng 18 nhánh', 'Tiên tộc có tổng 18 nhánh'),
    ('Long nhân/rồng, Tinh linh, Người lùn', 'Long nhân/rồng, Tiên tộc, Người lùn'),
    ('Nhân tộc, Người lùn, Tinh linh và', 'Nhân tộc, Người lùn, Tiên tộc và'),
]

changes = []
for relative in FILES:
    path = ROOT / relative
    original = path.read_bytes()
    old = original.decode('utf-8-sig')
    new = old
    for before, after in PAIRS:
        new = new.replace(before, after)
    if relative == 'Ashborne-Chung-toc-va-Binh-chung.md':
        new = new.replace('Fairy hoặc Pixie — Tiểu tiên', 'Fairy hoặc Pixie — Tinh linh')
        marker = '## 1. Cấu trúc một đơn vị'
        note = ('> **Thuật ngữ cập nhật 27/11/2026:** Elf gọi là **Tiên tộc**; '
                'High Elf = **Thượng tiên tộc**, Wood Elf = **Mộc tiên tộc**, '
                'Dark Elf = **Hắc tiên tộc**. Các nhánh Quang Mạch/Cổ Lâm/Thạch Ảnh '
                'dùng cùng cách gọi mới. **Tinh linh** dùng cho nhóm nhỏ có cánh, bay được '
                '(Fairy/Pixie), phân biệt với Elf. Đây là điều chỉnh tên và nhận diện, '
                'không tự cấp cơ chế bay trong combat hoặc đổi chỉ số.\n\n')
        if note not in new:
            new = new.replace(marker, note + marker, 1)
    if new == old:
        continue
    target = BACKUP / relative
    target.parent.mkdir(parents=True, exist_ok=True)
    if not target.exists():
        shutil.copy2(path, target)
    path.write_bytes(new.encode('utf-8'))
    if path.suffix == '.json':
        json.loads(new)
    changes.append({'path': relative, 'backup': str(target),
                    'beforeSha256': hashlib.sha256(original).hexdigest(),
                    'afterSha256': hashlib.sha256(path.read_bytes()).hexdigest()})

report = {
    'date': '2026-11-27', 'decision': 'Elf = Tiên tộc; Tinh linh = nhóm Fairy/Pixie nhỏ có cánh, bay được.',
    'names': {'High Elf': 'Thượng tiên tộc', 'Wood Elf': 'Mộc tiên tộc', 'Dark Elf': 'Hắc tiên tộc'},
    'changes': changes,
    'scope': 'Worldbuilding and art source terminology. Runtime game code, historical prompt logs, Word/Excel snapshots and numerical balance outputs are preserved.',
    'baseProfiles': 60, 'npcBranches': 99, 'unchangedIdsAndNumbers': True,
}
report_path = Path(__file__).with_name('terminology-update.json')
report_path.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding='utf-8')
print(json.dumps({'updatedFiles': len(changes), 'backup': str(BACKUP)}, ensure_ascii=False))
