#%%
import yaml
import os
#%%
dataset_path = r"c:\Users\BiaDigi.com\Desktop\Candlestick-Pattern-Recognition\candelStick_dataset"  

data_config = {
    'path': dataset_path,          
    'train': 'train/images',       
    'val': 'val/images',            
    'nc': 4,                        
    'names': ['doji', 'hammer','hanging_man', 'marubozu']        
}

yaml_file = os.path.join(dataset_path, 'dataset.yaml')
with open(yaml_file, 'w') as f:
    yaml.dump(data_config, f, default_flow_style=False, allow_unicode=True)

print(f"data.yaml created at: {yaml_file}")
print("\nFile contents:")
print(yaml.dump(data_config, default_flow_style=False))
# %%
