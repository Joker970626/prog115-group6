"""處理函式.py — 第6組的處理函式（報告要寫出這個檔名）

先放一個範例：TIR（目標範圍內的比例）。換成你們題目需要的函式。
"""
COL = "血糖"
def hourly_avg(frame):
    """計算一天 24 小時各小時的平均血糖。

    回傳各小時的平均血糖。
    frame 是 None 或空的，回傳 None。
    """
    if frame is None or len(frame) == 0:
        return None

    # 依照時間取出小時
    hourly = frame.groupby(frame["時間"].dt.hour)[COL].mean()

    return hourly.round(1)


def highest_hour(frame):
    """找出平均血糖最高的小時。"""
    result = hourly_avg(frame)

    if result is None or result.empty:
        return None

    hour = result.idxmax()
    return hour, result.max()


def lowest_hour(frame):
    """找出平均血糖最低的小時。"""
    result = hourly_avg(frame)

    if result is None or result.empty:
        return None

    hour = result.idxmin()
    return hour, result.min()

def tir(frame, low=70, high=180):
    """回傳血糖在 low–high（含兩端）之間的百分比，取到小數第一位。

    frame 是 None 或空的，回傳 None（不要讓程式除以 0 而中斷）。
    """
    if frame is None or len(frame) == 0:
        return None
    g = frame[COL]
    return round(g.between(low, high).mean() * 100, 1)
