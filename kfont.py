"""노트북 그림의 한글 글꼴: 강좌 저장소에 넣은 IBM Plex Sans KR(OFL)을 matplotlib 에 등록한다.

노트북 첫 그림 셀 위에서 한 번:
    import sys, pathlib
    sys.path.insert(0, str(next(p for p in [pathlib.Path.cwd(), *pathlib.Path.cwd().parents] if (p / "kfont.py").exists())))
    import kfont; kfont.setup()
운영체제에 한글 글꼴이 없어도(격리 환경 · 서버) 그림 글자가 네모로 깨지지 않는다.
"""
from pathlib import Path

FONT = Path(__file__).resolve().parent / "fonts" / "IBMPlexSansKR-Regular.ttf"


def setup():
    import matplotlib
    from matplotlib import font_manager
    if FONT.exists():
        font_manager.fontManager.addfont(str(FONT))
        name = font_manager.FontProperties(fname=str(FONT)).get_name()
        matplotlib.rcParams["font.family"] = [name, "DejaVu Sans"]
    matplotlib.rcParams["axes.unicode_minus"] = False   # 한글 글꼴에서 빼기 기호(−)가 네모로 나오지 않게
    return matplotlib.rcParams["font.family"]
