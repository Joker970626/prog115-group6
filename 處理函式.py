"處理函式.py — 第6組的處理函式（報告要寫出這個檔名）
import numpy as np
import pandas as pd


def assign_period(hour):
  """將 24 小時制（0-23）分類為四大時段（依第 6 組定義）"""
  if hour in (22, 23, 0, 1, 2, 3, 4, 5):
    return '夜間'
  elif hour in (6, 7, 8, 9, 10, 11):
    return '早上'
  elif hour in (12, 13, 14, 15, 16, 17):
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

  if time_col is None:
    time_col = [
        col
        for col in data.columns
        if any(kw in col.lower() for kw in ('time', 'date', '時間', '日期'))
    ][0]
  if glucose_col is None:
    glucose_col = [
        col
        for col in data.columns
        if any(kw in col.lower() for kw in ('glucose', 'value', '血糖', '數值'))
    ][0]

  data['DateTime'] = pd.to_datetime(data[time_col])
  data['Hour'] = data['DateTime'].dt.hour
  data['時段'] = data['Hour'].apply(assign_period)
  data[glucose_col] = pd.to_numeric(data[glucose_col], errors='coerce')

  hourly = (
      data.groupby('Hour')[glucose_col]
      .agg(有效筆數='count', 平均血糖='mean')
      .reset_index()
  )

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
