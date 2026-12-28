import os
import pandas as pd
from 處理函式 import hourly_glucose_summary
from 測資 import run_all_tests

# 1. 真實資料集檢查（驗證病患 A 與病患 B 筆數與統計結果）
if os.path.exists("data/cgm_one_patient.csv"):
  df_a = pd.read_csv("data/cgm_one_patient.csv")
  assert len(df_a) == 658, f"病患 A 總筆數應為 658，實際是 {len(df_a)}"
  summary_a, max_h_a, max_v_a, min_h_a, min_v_a = hourly_glucose_summary(df_a)
  assert (
      len(summary_a) == 24
  ), f"病患 A 應涵蓋 24 個小時，實際只有 {len(summary_a)} 個小時"
  assert (
      max_h_a == 8 and max_v_a == 243.0
  ), f"病患 A 最高平均應為 8 點 (243.0)，實際為 {max_h_a} 點 ({max_v_a})"
  assert (
      min_h_a == 14 and min_v_a == 153.97
  ), f"病患 A 最低平均應為 14 點 (153.97)，實際為 {min_h_a} 點 ({min_v_a})"

if os.path.exists("data/cgm_patient_b.csv"):
  df_b = pd.read_csv("data/cgm_patient_b.csv")
  assert len(df_b) == 1236, f"病患 B 總筆數應為 1236，實際是 {len(df_b)}"

# 2. 執行測資.py 裡的 H1、H2、H3 驗證
run_all_tests()

print("全部檢查通過")
