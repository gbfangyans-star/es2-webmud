from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]


def test_weapon_does_not_call_protected_improve_skill():
    # 武器（例如 /obj/area/obj/dagger）多半沒有權限呼叫玩家受保護的 improve_skill()，
    # 重擊術觸發時會出錯、讓玩家心跳停掉而不再出招（2026-12-05 振武校場假人回報）。
    s = (ROOT / 'source/upstream/mudlib/feature/equip.c').read_text(encoding='utf-8')
    assert not re.search(r'owner->improve_skill\(', s)
    assert 'owner->improve_skill_exact("powerblow", exp > 0 ? exp : 1);' in s
