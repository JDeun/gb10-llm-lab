"""공개 저장소에 사내 참조가 들어가지 못하게 CI 에서 막는다.

로컬 pre-commit 훅은 클론마다 따로 설치해야 하고 --no-verify 로 건너뛸 수 있다. 이 저장소는
두 대에서 쓰고 커밋 대부분은 무인 실행기가 만든다. CI 는 모든 푸시에서 돌기 때문에
사람이 설치를 잊어도 걸린다.

러너에는 사이트 패턴 파일이 없으므로 일반 패턴 -- 키 모양, 주소 대역 -- 만 적용된다.
그걸로 충분한 이유는, 실제로 빠져나간 것이 바로 그 일반 패턴에 해당하는 주소였기 때문이다.
"""
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TOOL = ROOT / "automation" / "tools" / "check_public_leak.py"


class PublicLeakCheck(unittest.TestCase):
    def test_patterns_are_sound(self):
        """알려진 오탐은 걸리지 않고, 지어낸 양성 표본은 걸린다."""
        r = subprocess.run([sys.executable, str(TOOL), "selftest"],
                           capture_output=True, text=True, cwd=ROOT)
        self.assertEqual(r.returncode, 0, f"자가 검사 실패:\n{r.stdout}\n{r.stderr}")

    def test_repository_is_clean(self):
        """추적 중인 파일과 아직 추적되지 않는 파일 모두 검사한다."""
        r = subprocess.run([sys.executable, str(TOOL)], capture_output=True, text=True, cwd=ROOT)
        self.assertEqual(r.returncode, 0, f"사내 참조가 발견됐습니다:\n{r.stdout}")


if __name__ == "__main__":
    unittest.main()
