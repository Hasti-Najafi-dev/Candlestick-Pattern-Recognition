#%%
import pandas as pd
import mplfinance as mpf
from datetime import datetime, timedelta
import talib
import numpy as np
import matplotlib.pyplot as plt
import os
#%%
df = pd.read_csv('C:/Users/BiaDigi.com/Desktop/Candlestick-Pattern-Recognition/candelStick_dataset/ohlc/OHLC_VN30F1M.csv')
df['Time'] = pd.to_datetime(df['Time'])
df.set_index('Time' , inplace=True)
df.sort_index(inplace=True)
#%%
def detect_patterns(df_slice):
    
    labels = np.full(len(df_slice), -1, dtype=np.int8)

    open_ = df_slice['Open'].values
    high = df_slice['High'].values
    low = df_slice['Low'].values
    close = df_slice['Close'].values

    # Doji
    doji = talib.CDLDOJI(open_, high, low, close)

    # Hammer
    hammer = talib.CDLHAMMER(open_, high, low, close)

    # Hanging Man
    hanging = talib.CDLHANGINGMAN(open_, high, low, close)

    # Marubozu
    marubozu = talib.CDLMARUBOZU(open_, high, low, close)


    labels[doji != 0] = 0
    labels[hammer != 0] = 1
    labels[hanging != 0] = 2
    labels[marubozu != 0] = 3


    pattern_indices = list(zip(
        np.where(labels != -1)[0],
        labels[labels != -1]
    ))

    return labels.tolist(), pattern_indices

#%%
def get_bounding_boxes(ax, fig, data_slice, pattern_indices, candle_width=0.6):
    """
    ax : محور اصلی mplfinance
    fig : شیء figure
    data_slice : دیتای بازه‌ی زمانی
    pattern_indices : خروجی detect_patterns()
    candle_width : عرض تقریبی کندل در mplfinance

    خروجی: لیست bbox ها در فرمت YOLO
    [class_id, x_center, y_center, width, height]
    """

    # لازم است قبل از transform رسم کامل شده باشد
    fig.canvas.draw()

    img_w, img_h = fig.canvas.get_width_height()

    boxes = []

    for idx, label in pattern_indices:

        # اندیس سه کندل (چپ، هدف، راست)
        left_idx = max(idx - 1, 0)
        right_idx = min(idx + 1, len(data_slice) - 1)

        # بیشترین High و کمترین Low بین سه کندل
        high = data_slice["High"].iloc[left_idx:right_idx + 1].max()
        low = data_slice["Low"].iloc[left_idx:right_idx + 1].min()

        # مختصات دیتایی چهار گوشه bbox
        x_left = left_idx - candle_width / 2
        x_right = right_idx + candle_width / 2
        y_top = high
        y_bottom = low

        # تبدیل مختصات داده به پیکسل
        left_px, top_px = ax.transData.transform((x_left, y_top))
        right_px, bottom_px = ax.transData.transform((x_right, y_bottom))

        # چون محور تصویر برعکس است
        x1 = min(left_px, right_px)
        x2 = max(left_px, right_px)
        y1 = min(top_px, bottom_px)
        y2 = max(top_px, bottom_px)

        # تبدیل به فرمت YOLO (نرمال‌شده)
        x_center = ((x1 + x2) / 2) / img_w
        y_center = 1 - (((y1 + y2) / 2) / img_h)

        width = (x2 - x1) / img_w
        height = (y2 - y1) / img_h

        # محدودسازی برای اطمینان
        x_center = np.clip(x_center, 0, 1)
        y_center = np.clip(y_center, 0, 1)
        width = np.clip(width, 0, 1)
        height = np.clip(height, 0, 1)

        boxes.append([label, x_center, y_center, width, height])

    return boxes

#%%
start_time = df.index[0] 
end_time = df.index[-1]   
interval = timedelta(hours=1)  

all_results = []
current_start = start_time
i = 0

os.makedirs('./images', exist_ok=True)
os.makedirs('./labels', exist_ok=True)

custom_style = mpf.make_mpf_style(
    base_mpf_style='charles',
    facecolor='black',
    edgecolor='black',
    figcolor='black',
    gridcolor='#333333',
    gridstyle=':',
    rc={
        'axes.labelcolor': 'white',
        'xtick.color': 'white',
        'ytick.color': 'white',
        'text.color': 'white',
        'axes.edgecolor': 'white'
    }
)
#%%
BlackFlag = False
while current_start < end_time:

    current_end = current_start + interval
    if current_end > end_time:
        current_end = end_time

    data_slice = df.loc[current_start:current_end]

    if len(data_slice) > 10:

        labels, pattern_indices = detect_patterns(data_slice)
        
        if not BlackFlag:
            fig, axlist = mpf.plot(
                data_slice,
                type='candle',
                volume=False,
                figsize=(6.4, 6.4),
                style='charles',
                returnfig=True
            )
            
        else:
            fig , axlist = mpf.plot(
                data_slice,
                type= 'candle',
                volume = False,
                figsize = (6.4, 6.4),
                style=custom_style,
                returnfig = True
            )
            fig.patch.set_facecolor('black')
            

        ax = axlist[0]
        if BlackFlag:
            ax.set_facecolor('black')

        boxes = get_bounding_boxes(ax, fig, data_slice, pattern_indices)
        
        if not BlackFlag:
            fig.savefig(f'images/chart_{i}.jpg', dpi=100)
        else:
            fig.savefig(f'images/chart_{i}.jpg', dpi=100, facecolor='black')
        plt.close(fig)

        if boxes:
            with open(f'labels/chart_{i}.txt', 'w') as f:
                for box in boxes:
                    f.write(
                        f"{box[0]} {box[1]:.6f} {box[2]:.6f} "
                        f"{box[3]:.6f} {box[4]:.6f}\n"
                    )

        i += 1

    current_start = current_end
    BlackFlag = not BlackFlag

 
#%%
def visualize_boxes(image_path, label_path):
    import cv2
    import matplotlib.pyplot as plt
    
    
    img = cv2.imread(image_path)
    h, w = img.shape[:2]
    
    
    with open(label_path, 'r') as f:
        lines = f.readlines()
    
   
    for line in lines:
        class_id, x_center, y_center, width, height = map(float, line.split())
        
        
        x_center = int(x_center * w)
        y_center = int(y_center * h)
        width = int(width * w)
        height = int(height * h)
        
        x1 = int(x_center - width/2)
        y1 = int(y_center - height/2)
        x2 = int(x_center + width/2)
        y2 = int(y_center + height/2)
        
        
        cv2.rectangle(img, (x1, y1), (x2, y2), (0, 255, 0), 2)
        cv2.putText(img, f'Class {int(class_id)}', (x1, y1-10), 
                    cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0,255,0), 2)
    
    plt.figure(figsize=(12,8))
    plt.imshow(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))
    plt.show()


visualize_boxes('images/chart_0.jpg', 'labels/chart_0.txt')
# %%
