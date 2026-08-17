#%%
from PIL import Image, ImageDraw
from glob import glob
import random
import os
#%%
IMAGE_WIDTH = 224
IMAGE_HEIGHT = 224 
PADDING = 25

#%%
pattern_paths = glob('./pattern/**/**.jpg', recursive=True)
pattern_paths = sorted(pattern_paths)
os.makedirs('./val/images', exist_ok=True)
os.makedirs('./val/labels', exist_ok=True)
#%%
for idx, path in enumerate(pattern_paths):
    label_name = path.split('\\')[-2]
    if label_name in ['hammer', 'hanging_man']:
        label_name = 'hammer_man'
        LEN_PATTERN_INST = 25
        LEN_CLASS = 250
    else:
        LEN_CLASS = 500
        LEN_PATTERN_INST = 50
    for i in range (LEN_CLASS//LEN_PATTERN_INST):
        inner_image = Image.open(path).convert('RGB')
        back_color = path.split('\\')[-1].split('_')[0]
        back_grand = Image.new('RGB', (IMAGE_WIDTH, IMAGE_HEIGHT), back_color)
        
        scale_factor = random.uniform(0.5, 1.5)  
        new_w = int(inner_image.width * scale_factor)
        new_h = int(inner_image.height * scale_factor)
        inner_image = inner_image.resize((new_w, new_h), Image.Resampling.LANCZOS)
        
        inner_w, inner_h = inner_image.size
        
        max_x = IMAGE_WIDTH - inner_w - PADDING
        max_y = IMAGE_HEIGHT - inner_h - PADDING
        
        if max_x <= PADDING or max_y <= PADDING:
            print(f"Warning: Image {path} too large for padding")
            continue
        
        x = random.uniform(PADDING, max_x)
        y = random.uniform(PADDING, max_y)
        
        back_grand.paste(inner_image, (int(x), int(y)))
        
        x_min = x
        y_min = y
        x_max = x + inner_w
        y_max = y + inner_h
        
        center_x = (x_min + x_max) / 2.0 / IMAGE_WIDTH
        center_y = (y_min + y_max) / 2.0 / IMAGE_HEIGHT
        bbox_width = inner_w / IMAGE_WIDTH
        bbox_height = inner_h / IMAGE_HEIGHT
        
        
        
        
        class_mapping = {
            'doji':0,
            'hammer_man': 1,
            'marubozu': 2
        }
        class_id = class_mapping.get(label_name, 0)
        

        img_filename = f'image_{idx:05d}_{i}.jpg'
        back_grand.save(f'./val/images/{img_filename}')
        
        label_filename = f'image_{idx:05d}_{i}.txt'
        with open(f'./val/labels/{label_filename}', 'w') as f:
            f.write(f"{class_id} {center_x:.6f} {center_y:.6f} {bbox_width:.6f} {bbox_height:.6f}\n")
        
        
        # if idx < 5:  
        #     draw = ImageDraw.Draw(back_grand)
        #     draw.rectangle([x_min, y_min, x_max, y_max], outline='red', width=2)
        #     back_grand.save(f'./candelStick_dataset/debug_{idx}.png')
        
        print(f"Saved {img_filename} with bbox: center=({center_x:.3f}, {center_y:.3f}) size=({bbox_width:.3f}, {bbox_height:.3f})")
        
# %%
