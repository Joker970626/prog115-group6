import numpy as np
import pandas as pd
from 處理函式 import assign_period, hourly_glucose_summary

# ==========================================
# 1. 老師 12/24 公告三組指定測資定義
#    H1: 邊界測試 (05:59 夜間 vs 06:00 早上)
#    H2: 缺值測試 (5 時含一筆 None，分母應為 1)
#    H3: 空組測試 (6 時全為 None，回傳無資料)
# ==========================================

H1 = pd.DataFrame({
    "時間": (
        "2021-07-30 05:00",
        "2021-07-30 05:59",
        "2021-07-30 06:00",
        "2021-07-30 06:59",
    ),
    "血糖": (100, 120, 200, 220),
})

H2 = pd.DataFrame({
    "時間": (
        "2021-07-30 05:00",
        "2021-07-30 05:15",
        "2021-07-30 06:00",
        "2021-07-30 06:15",
    ),
    "血糖": (100, None, 200, 220),
})

H3 = pd.DataFrame({
    "時間": (
        "2021-07-30 05:00",
        "2021-07-30 05:15",
        "2021-07-30 06:00",
        "2021-07-30 06:15",
    ),
    "血糖": (100, 120, None, None),
})


# ==========================================
# 2. 印出詳細測資結果（供報告與驗證頁截圖使用）
# ==========================================
def print_test_report(test_df, name):
  print(f"\n{'='*10} 測試 {name} {'='*10}")
  summary, max_h, max_v, min_h, min_v = hourly_glucose_summary(
      test_df, "時間", "血糖"
  )
  hourly = summary.set_index("Hour")

  for h in (5, 6):
    period_str = assign_period(h)
    if h in hourly.index and hourly.loc[h, "有效筆數"] > 0:
      cnt = int(hourly.loc[h, "有效筆數"])
      avg = f"{hourly.loc[h, '平均血糖']:.1f}"
    else:
      cnt = 0
      avg = "無資料"
    print(f"  {h} 時 ({period_str}) {cnt} 筆、平均 {avg}")

  if max_h is not None and min_h is not None:
    print(
        f"  最高: {max_h} 時 ({assign_period(max_h)}) 平均 {max_v}、最低: {min_h} 時"
        f" ({assign_period(min_h)}) 平均 {min_v}"
    )


# ==========================================
# 3. 自動化 assert 斷言驗證
# ==========================================
def run_all_tests():
  # 驗證 H1（邊界測試）
  res_h1, max_h1, max_v1, min_h1, min_v1 = hourly_glucose_summary(
      H1, "時間", "血糖"
  )
  res_h1 = res_h1.set_index("Hour")
  assert assign_period(5) == "夜間" and assign_period(6) == "早上", "H1 時段邊界分類錯誤"
  assert (
      res_h1.loc[5, "有效筆數"] == 2 and res_h1.loc[5, "平均血糖"] == 110.0
  ), "H1 5時計算錯誤"
  assert (
      res_h1.loc[6, "有效筆數"] == 2 and res_h1.loc[6, "平均血糖"] == 210.0
  ), "H1 6時計算錯誤"
  assert max_h1 == 6 and min_h1 == 5, "H1 最高/最低時段判斷錯誤"

  # 驗證 H2（缺值測試）
  res_h2, max_h2, max_v2, min_h2, min_v2 = hourly_glucose_summary(
      H2, "時間", "血糖"
  )
  res_h2 = res_h2.set_index("Hour")
  assert (
      res_h2.loc[5, "有效筆數"] == 1 and res_h2.loc[5, "平均血糖"] == 100.0
  ), "H2 缺值未正確排除"
  assert (
      res_h2.loc[6, "有效筆數"] == 2 and res_h2.loc[6, "平均血糖"] == 210.0
  ), "H2 6時計算錯誤"
  assert max_h2 == 6 and min_h2 == 5, "H2 最高/最低時段判斷錯誤"

  # 驗證 H3（空組測試）
  res_h3, max_h3, max_v3, min_h3, min_v3 = hourly_glucose_summary(
      H3, "時間", "血糖"
  )
  res_h3 = res_h3.set_index("Hour")
  assert (
      res_h3.loc[5, "有效筆數"] == 2 and res_h3.loc[5, "平均血糖"] == 110.0
  ), "H3 5時計算錯誤"
  assert res_h3.loc[6, "有效筆數"] == 0 and pd.isna(
      res_h3.loc[6, "平均血糖"]
  ), "H3 6時空組處理錯誤"
  assert max_h3 == 5 and min_h3 == 5, "H3 單一有效組最高/最低判斷錯誤"


if __name__ == "__main__":
  print_test_report(H1, "H1 邊界")
  print_test_report(H2, "H2 缺值")
  print_test_report(H3, "H3 空組")
  run_all_tests()
  print("\n三組測資（H1、H2、H3）全部驗證通過！")

