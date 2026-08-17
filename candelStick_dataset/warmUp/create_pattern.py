#%%
from PIL import Image, ImageDraw
import random
import os
from typing import Dict, List
from datetime import datetime
import json

IMAGE_WIDTH = 50
IMAGE_HIGH = 100

IMAGE_CENTER = (IMAGE_WIDTH/2 , IMAGE_HIGH/2)
CANDLE_WIDTH = 20

SAMPLES_PER_PATTERN: Dict[str, int] = {
    'doji': 50,         
    'hammer': 25,         
    'hanging_man': 25,   
    'marubozu': 50       
}
DATASET_PATH = './pattern'

#%%
def safe_rectangle(draw, xy, fill=None, outline=None):
    x0, y0, x1, y1 = xy
    x0, x1 = min(x0, x1), max(x0, x1)
    y0, y1 = min(y0, y1), max(y0, y1)
    draw.rectangle((x0, y0, x1, y1), fill=fill, outline=outline)

#%%
def draw_doji(draw, color):
    x1_top_c = IMAGE_CENTER[0]
    y1_top_c = random.uniform(IMAGE_HIGH/4, IMAGE_HIGH-IMAGE_HIGH/4)
    x2_top_c = x1_top_c
    y2_top_c = random.uniform(y1_top_c+2, IMAGE_HIGH-IMAGE_HIGH/4)
    draw.line([(x1_top_c, y1_top_c), (x2_top_c, y2_top_c)], fill=color)
    x1_rec_c = x2_top_c - CANDLE_WIDTH/2
    y1_rec_c = y2_top_c
    x2_rec_c = x2_top_c + CANDLE_WIDTH/2
    y2_rec_c = y2_top_c + 1
    safe_rectangle(draw, (x1_rec_c, y1_rec_c, x2_rec_c, y2_rec_c), fill=color, outline=color)
    x1_bottem_c = x1_top_c
    y1_bottem_c = y2_rec_c
    x2_bottem_c = x1_bottem_c
    y2_bottem_c = random.uniform(y1_bottem_c+2, IMAGE_HIGH-IMAGE_HIGH/4)
    draw.line([(x1_bottem_c, y1_bottem_c), (x2_bottem_c, y2_bottem_c)], fill=color)
    
def draw_hammer(draw, color):
    x1_top_c = IMAGE_CENTER[0]
    y1_top_c = random.uniform(IMAGE_HIGH/4, IMAGE_HIGH/2)
    x2_top_c = x1_top_c
    y2_top_c = random.uniform(y1_top_c, min(y1_top_c + 5, IMAGE_HIGH/2))
    draw.line([(x1_top_c, y1_top_c), (x2_top_c, y2_top_c)], fill=color)
    
    if color == 'red':
        x1_rec_c = x2_top_c - CANDLE_WIDTH/2
        y1_rec_c = y2_top_c
        x2_rec_c = x2_top_c + CANDLE_WIDTH/2
        y2_rec_c = random.uniform(y1_rec_c + CANDLE_WIDTH, min(y1_rec_c + (5*CANDLE_WIDTH)/3, IMAGE_HIGH-IMAGE_HIGH/4))
        safe_rectangle(draw, (x1_rec_c, y1_rec_c, x2_rec_c, y2_rec_c), fill=color, outline=color)
        x1_bottem_c = x1_top_c
        y1_bottem_c = y2_rec_c
        x2_bottem_c = x1_bottem_c
        y2_bottem_c = random.uniform(y1_bottem_c + 2*(y2_rec_c-y1_rec_c), min(y1_bottem_c + 3*(y2_rec_c-y1_rec_c), IMAGE_HIGH-IMAGE_HIGH/4))
        draw.line([(x1_bottem_c, y1_bottem_c), (x2_bottem_c, y2_bottem_c)], fill=color)
    else:  # green
        x2_rec_c = x2_top_c - CANDLE_WIDTH/2
        y2_rec_c = y2_top_c
        x1_rec_c = x2_top_c + CANDLE_WIDTH/2
        y1_rec_c = random.uniform(y2_rec_c + CANDLE_WIDTH, min(y2_rec_c + (5*CANDLE_WIDTH)/3, IMAGE_HIGH-IMAGE_HIGH/4))
        safe_rectangle(draw, (x2_rec_c, y2_rec_c, x1_rec_c, y1_rec_c), fill=color, outline=color)
        x1_bottem_c = x1_top_c
        y1_bottem_c = y1_rec_c
        x2_bottem_c = x1_bottem_c
        y2_bottem_c = random.uniform(y1_bottem_c + 2*(y1_rec_c-y2_rec_c), y1_bottem_c + 3*(y1_rec_c-y2_rec_c))
        draw.line([(x1_bottem_c, y1_bottem_c), (x2_bottem_c, y2_bottem_c)], fill=color)
        
def draw_hanging_man(draw, color):
    x1_top_c = IMAGE_CENTER[0]
    y1_top_c = random.uniform(IMAGE_HIGH/4, IMAGE_HIGH/2)
    x2_top_c = x1_top_c
    y2_top_c = random.uniform(y1_top_c, min(y1_top_c + 5, IMAGE_HIGH/2))
    draw.line([(x1_top_c, y1_top_c), (x2_top_c, y2_top_c)], fill=color)
    
    if color == 'red':
        x1_rec_c = x2_top_c - CANDLE_WIDTH/2
        y1_rec_c = y2_top_c
        x2_rec_c = x2_top_c + CANDLE_WIDTH/2
        y2_rec_c = y1_rec_c + CANDLE_WIDTH 
        safe_rectangle(draw, (x1_rec_c, y1_rec_c, x2_rec_c, y2_rec_c), fill=color, outline=color)
        x1_bottem_c = x1_top_c
        y1_bottem_c = y2_rec_c
        x2_bottem_c = x1_bottem_c
        y2_bottem_c = random.uniform(y1_bottem_c + 3*CANDLE_WIDTH, min(y1_bottem_c + 4*CANDLE_WIDTH, IMAGE_HIGH-IMAGE_HIGH/4))
        draw.line([(x1_bottem_c, y1_bottem_c), (x2_bottem_c, y2_bottem_c)], fill=color)
    else:  # green
        x2_rec_c = x2_top_c - CANDLE_WIDTH/2
        y2_rec_c = y2_top_c
        x1_rec_c = x2_top_c + CANDLE_WIDTH/2
        y1_rec_c = y2_rec_c + CANDLE_WIDTH 
        safe_rectangle(draw, (x2_rec_c, y2_rec_c, x1_rec_c, y1_rec_c), fill=color, outline=color)
        x1_bottem_c = x1_top_c
        y1_bottem_c = y1_rec_c
        x2_bottem_c = x1_bottem_c
        y2_bottem_c = random.uniform(y1_bottem_c + 3*CANDLE_WIDTH, min(y1_bottem_c + 4*CANDLE_WIDTH, IMAGE_HIGH-IMAGE_HIGH/4))
        draw.line([(x1_bottem_c, y1_bottem_c), (x2_bottem_c, y2_bottem_c)], fill=color)
        
def draw_marubozu(draw, color):
    x1_top_c = IMAGE_CENTER[0]
    y1_top_c = random.uniform(IMAGE_HIGH/4, IMAGE_HIGH/2)
    x2_top_c = x1_top_c
    y2_top_c = random.uniform(y1_top_c, y1_top_c + 3)
    draw.line([(x1_top_c, y1_top_c), (x2_top_c, y2_top_c)], fill=color)
    
    if color == 'red':
        x1_rec_c = x2_top_c - CANDLE_WIDTH/2
        y1_rec_c = y2_top_c
        x2_rec_c = x2_top_c + CANDLE_WIDTH/2
        y2_rec_c = y2_top_c + 50
        safe_rectangle(draw, (x1_rec_c, y1_rec_c, x2_rec_c, y2_rec_c), fill=color, outline=color)
        x1_bottem_c = x1_top_c
        y1_bottem_c = y2_rec_c
        x2_bottem_c = x1_bottem_c
        y2_bottem_c = random.uniform(y1_bottem_c, y1_bottem_c + 3)
        draw.line([(x1_bottem_c, y1_bottem_c), (x2_bottem_c, y2_bottem_c)], fill=color)
    else:  # green
        x2_rec_c = x2_top_c - CANDLE_WIDTH/2
        y2_rec_c = y2_top_c
        x1_rec_c = x2_top_c + CANDLE_WIDTH/2
        y1_rec_c = y2_top_c + 50
        safe_rectangle(draw, (x2_rec_c, y2_rec_c, x1_rec_c, y1_rec_c), fill=color, outline=color)
        x1_bottem_c = x1_top_c
        y1_bottem_c = y1_rec_c
        x2_bottem_c = x1_bottem_c
        y2_bottem_c = random.uniform(y1_bottem_c, y1_bottem_c + 3)
        draw.line([(x1_bottem_c, y1_bottem_c), (x2_bottem_c, y2_bottem_c)], fill=color)

def save_dataset_info(dataset_info: List[Dict], filename: str = 'pattern_info.json'):
    
    info_file_path = os.path.join(DATASET_PATH, filename)
    
    full_info = {
        'created_at': datetime.now().isoformat(),
        'total_images': len(dataset_info),
        'patterns_summary': {},
    }
    
    for info in dataset_info:
        pattern = info['pattern']
        if pattern not in full_info['patterns_summary']:
            full_info['patterns_summary'][pattern] = {
                'total': 0,
                'white_bg': 0,
                'black_bg': 0,
                'red_candle': 0,
                'green_candle': 0
            }
        full_info['patterns_summary'][pattern]['total'] += 1
        if info['background'] == 'white':
            full_info['patterns_summary'][pattern]['white_bg'] += 1
        else:
            full_info['patterns_summary'][pattern]['black_bg'] += 1
        if info['candle_color'] == 'red':
            full_info['patterns_summary'][pattern]['red_candle'] += 1
        else:
            full_info['patterns_summary'][pattern]['green_candle'] += 1
    
    with open(info_file_path, 'w', encoding='utf-8') as f:
        json.dump(full_info, f, indent=4, ensure_ascii=False)
#%%
def main():
    dataset_info = [] 
    
    for pattern, inst_num in SAMPLES_PER_PATTERN.items():
        for i in range(inst_num):

            if i < inst_num // 2:
                back_color = 'white'
            else:
                back_color = 'black'
            
            image = Image.new('RGB', (IMAGE_WIDTH, IMAGE_HIGH), back_color)
            draw = ImageDraw.Draw(image)
            candle_color = random.choice(['red', 'green'])
            
            if pattern == 'doji':
                draw_doji(draw, candle_color)
            elif pattern == 'hammer':
                draw_hammer(draw, candle_color)
            elif pattern == 'hanging_man':
                draw_hanging_man(draw, candle_color)
            elif pattern == 'marubozu':
                draw_marubozu(draw, candle_color)
            
            os.makedirs(f'{DATASET_PATH}/{pattern}', exist_ok=True)
            image_path = f'{DATASET_PATH}/{pattern}/{back_color}_{candle_color}_{i}.jpg'
            image.save(image_path)
            
            image_info = {
                'pattern': pattern,
                'image_id': i,
                'filename': f'{back_color}_{candle_color}_{i}.jpg',
                'path': image_path,
                'background': back_color,
                'candle_color': candle_color,
                'image_size': {'width': IMAGE_WIDTH, 'height': IMAGE_HIGH},
                'candle_width': CANDLE_WIDTH
            }
            dataset_info.append(image_info)
    

    save_dataset_info(dataset_info)

if __name__ == "__main__":
    main()
# %%
