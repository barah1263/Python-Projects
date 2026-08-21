# -*- coding: utf-8 -*-
"""
Created on Sat Jul 18 21:40:46 2026

@author: PC
"""

import pandas as pd
import numpy as np

# 1) تحميل البيانات من ملف CSV
df = pd.read_csv('gold_model_data.csv')

# 2) تحويل عمود التاريخ إلى نوع تاريخ وترتيب البيانات
df['date'] = pd.to_datetime(df['date'])
df = df.sort_values(by='date')

# 3) اختيار سوق صنعاء فقط وسوق الصرافين (إن وجد هذا العمود)
df_sanaa = df[(df['market_city'] == 'Sanaa') & (df['market_type'] == 'retail_fx')].copy()

# 4) التأكد من عدم وجود قيم مفقودة في العمود الهدف
df_sanaa = df_sanaa.dropna(subset=['usd_sell_rate_yer'])

# 5) إعادة ترتيب بعد التصفية
df_sanaa = df_sanaa.sort_values(by='date').reset_index(drop=True)