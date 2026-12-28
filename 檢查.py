"""檢查.py — 一定要成立的事，寫成會自己執行的檢查（W12、W15）

執行：python 檢查.py（Colab 裡寫 !python 檢查.py）
全部成立 → 印出「全部檢查通過」；有一條不成立 → 停在那一行，印出 AssertionError 和說明。

規則：每抓到一次 AI 的錯，就在最下面加一行 assert，並寫進 AI錯誤紀錄.md。
不要只在提示詞加一句「下次不要…」——AI 換一次對話可能又忘了，assert 每次執行都在。
"""
import os
import numpy as np
import pandas as pd
from 處理函式 import assign_period, hourly_glucose_summary

# ==========================================
# 1. 真實資料集檢查（檢查資料筆數與欄位是否正常）
# ==========================================
if os.path.exists("data/cgm_one_patient.csv"):
  df_a = pd.read_csv("data/cgm_one_patient.csv")
  assert len(df_a) == 658, f"病患 A 總筆數應為 658，實際是 {len(df_a)}"
  summary_a, max_h_a, max_v_a, min_h_a, min_v_a = hourly_glucose_summary(df_a)
  assert (
      len(summary_a) == 24
  ), f"病患 A 應涵蓋 24 個小時，實際只有 {len(summary_a)} 個小時"

if os.path.exists("data/cgm_patient_b.csv"):
  df_b = pd.read_csv("data/cgm_patient_b.csv")
  assert len(df_b) == 1236, f"病患 B 總筆數應為 1236，實際是 {len(df_b)}"

# ==========================================
# 2. 老師 12/24 公告三組指定測資驗證（H1 邊界、H2 缺值、H3 空組）
# ==========================================

# --- H1（邊界測試）：05:00/05:59 (夜間) vs 06:00/06:59 (早上) ---
H1 = pd.DataFrame({
    "時間": (
        "2021-07-30 05:00",
        "2021-07-30 05:59",
        "2021-07-30 06:00",
        "2021-07-30 06:59",
    ),
    "血糖": (100, 120, 200, 220),
})
res_h1, max_h1, max_v1, min_h1, min_v1 = hourly_glucose_summary(H1, "時間", "血糖")
res_h1 = res_h1.set_index("Hour")

assert assign_period(5) == "夜間" and assign_period(6) == "早上", "H1 時段邊界分類錯誤"
assert (
    res_h1.loc[5, "有效筆數"] == 2 and res_h1.loc[5, "平均血糖"] == 110.0
), "H1 5時計算錯誤"
assert (
    res_h1.loc[6, "有效筆數"] == 2 and res_h1.loc[6, "平均血糖"] == 210.0
), "H1 6時計算錯誤"
assert max_h1 == 6 and min_h1 == 5, "H1 最高/最低時段判斷錯誤"

# --- H2（缺值測試）：5 時含一筆 None，分母應為 1 而非 2 ---
H2 = pd.DataFrame({
    "時間": (
        "2021-07-30 05:00",
        "2021-07-30 05:15",
        "2021-07-30 06:00",
        "2021-07-30 06:15",
    ),
    "血糖": (100, None, 200, 220),
})
res_h2, max_h2, max_v2, min_h2, min_v2 = hourly_glucose_summary(H2, "時間", "血糖")
res_h2 = res_h2.set_index("Hour")

assert (
    res_h2.loc[5, "有效筆數"] == 1 and res_h2.loc[5, "平均血糖"] == 100.0
), "H2 缺值未正確排除"
assert (
    res_h2.loc[6, "有效筆數"] == 2 and res_h2.loc[6, "平均血糖"] == 210.0
), "H2 6時計算錯誤"
assert max_h2 == 6 and min_h2 == 5, "H2 最高/最低時段判斷錯誤"

# --- H3（空組測試）：6 時全為 None，應顯示無資料且不影響比較 ---
H3 = pd.DataFrame({
    "時間": (
        "2021-07-30 05:00",
        "2021-07-30 05:15",
        "2021-07-30 06:00",
        "2021-07-30 06:15",
    ),
    "血糖": (100, 120, None, None),
})
res_h3, max_h3, max_v3, min_h3, min_v3 = hourly_glucose_summary(H3, "時間", "血糖")
res_h3 = res_h3.set_index("Hour")

assert (
    res_h3.loc[5, "有效筆數"] == 2 and res_h3.loc[5, "平均血糖"] == 110.0
), "H3 5時計算錯誤"
assert res_h3.loc[6, "有效筆數"] == 0 and pd.isna(
    res_h3.loc[6, "平均血糖"]
), "H3 6時空組處理錯誤"
assert max_h3 == 5 and min_h3 == 5, "H3 單一有效組最高/最低判斷錯誤"

print("全部檢查通過")
