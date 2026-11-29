"""網頁終端機收到的中文字不能被切壞（2026-11-30）。

遊戲一次送 4096 位元組，網路再切成小段；一個中文字（3 位元組）被切在兩個 WebSocket 訊息之間時，
每個訊息各自解碼會變成「���」（help soldier.wuwei 的「對手」曾這樣吃字）。
每個連線要用同一個串流解碼器（stream: true）。"""
from pathlib import Path

APP = (Path(__file__).resolve().parents[1] / 'web' / 'app.js').read_text(encoding='utf-8')


def test_websocket_frames_use_one_streaming_decoder_per_connection():
    assert "const wsDecoder=new TextDecoder('utf-8');" in APP
    assert "wsDecoder.decode(e.data,{stream:true})" in APP
    assert "new TextDecoder('utf-8').decode(e.data)" not in APP
    assert "if(raw==='')return;" in APP   # 只收到半個字時沒有東西可顯示


def test_decoder_is_created_with_each_websocket():
    i = APP.index("const sock=ws=new WebSocket(")
    j = APP.index("const wsDecoder=new TextDecoder('utf-8');")
    k = APP.index("ws.onmessage=e=>{")
    assert i < j < k
