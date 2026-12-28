"處理函式.py — 第6組的處理函式（報告要寫出這個檔名）
import numpy as np
import pandas as pd


def assign_period(hour):
  """將 24 小時制（0-23）分類為四大時段（依第 6 組定義）"""
  if hour in:
    return '夜間'
  elif hour in:
    return '早上'
  elif hour in:
    return '下午'
  else:
    return '晚上'


def hourly_glucose_summary(df, time_col=None, glucose_col=None):
  """
    計算各小時的有效筆數與平均血糖，並找出最高與最低時段。
    回傳: (各小時統計表, 最高小時, 最高平均血糖, 最低小時, 最低平均血糖)
    """
  data = df.copy()
  if len(data) == 0:
    return pd.DataFrame(), None, None, None, None

  # 自動偵測時間與血糖欄位（若未指定）
  if time_col is None:
    time_col = [
        col
        for col in data.columns
        if any(kw in col.lower() for kw in ['time', 'date', '時間', '日期'])
    ][0]
  if glucose_col is None:
    glucose_col = [
        col
        for col in data.columns
        if any(kw in col.lower() for kw in ['glucose', 'value', '血糖', '數值'])
    ][0]

  # 轉換時間並取出小時，確保血糖為數值型態
  data['DateTime'] = pd.to_datetime(data[time_col])
  data['Hour'] = data['DateTime'].dt.hour
  data['時段'] = data['Hour'].apply(assign_period)
  data[glucose_col] = pd.to_numeric(data[glucose_col], errors='coerce')

  # 依小時分組計算有效筆數與平均血糖（count 與 mean 會自動排除 NaN 缺值）
  hourly = (
      data.groupby('Hour')[glucose_col]
      .agg(有效筆數='count', 平均血糖='mean')
      .reset_index()
  )

  # 篩選有有效資料的時段來找最高與最低
  valid_hourly = hourly[hourly['有效筆數'] > 0].dropna(subset=['平均血糖'])
  if valid_hourly.empty:
    return hourly, None, None, None, None

  max_r = valid_hourly.loc[valid_hourly['平均血糖'].idxmax()]
  min_r = valid_hourly.loc[valid_hourly['平均血糖'].idxmin()]

  return (
      hourly,
      int(max_r['Hour']),
      round(float(max_r['平均血糖']), 2),
      int(min_r['Hour']),
      round(float(min_r['平均血糖']), 2),
  )
