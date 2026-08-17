#%%
from ultralytics import YOLO
import os
#%%
DATA_YAML = r".\Candlestick-Pattern-Recognition\candelStick_dataset\dataset.yaml"

PROJECT_NAME = r".\Candlestick-Pattern-Recognition"
EXPERIMENT_NAME = "yolov11n_4classes_fineTune"

PRETRAINED_WEIGHTS = r".\Candlestick-Pattern-Recognition\yolov11n_4classes_fineTune - Copy\weights\last.pt"  
                          
EPOCHS = 50              
IMAGE_SIZE = 640           
BATCH_SIZE = 16            
WORKERS = 4      
#FREEZE_LAYERS = 9           
#%%

def train_yolo():

    if not os.path.exists(DATA_YAML):
        print(f"Error: dataset.yaml not found at {DATA_YAML}")
        print("Please create the data.yaml file first!")
        return

    print(f"Loading PRETRAINED WEIGHTS: {PRETRAINED_WEIGHTS}")
    model = YOLO(PRETRAINED_WEIGHTS)
    
    # print(f"\nall layers: {len(model.model.model)}")
    # print(f"layers will be freeze: {FREEZE_LAYERS}")
    # print(f"layers will be trainable: {FREEZE_LAYERS+1}")
    
    # print("\n FREEZE LAYERS:")
    # for i in range(FREEZE_LAYERS + 1):
    #     if i < len(model.model.model):
    #         print(f"layer {i}: {model.model.model[i].__class__.__name__}")
    
    # print("\nFREE LAYERS")
    # for i in range(FREEZE_LAYERS + 1, len(model.model.model)):
    #     print(f"layer {i}: {model.model.model[i].__class__.__name__}")
    

    print("\nStarting Fine-Tuning...")
    print(f"Dataset: {DATA_YAML}")
    print(f"Epochs: {EPOCHS}")
    print(f"Image size: {IMAGE_SIZE}")
    print(f"Batch size: {BATCH_SIZE}")
    print("-" * 50)
    
    results = model.train(
        data=DATA_YAML,          
        epochs=EPOCHS,           
        imgsz=IMAGE_SIZE,         
        batch=BATCH_SIZE,        
        workers=WORKERS,          
        project=PROJECT_NAME,     
        name=EXPERIMENT_NAME,     
        exist_ok=True,           
        #pretrained=False,         
        optimizer='auto',         
        verbose=True,             
        device='cuda',
        amp=False,
        #freeze=FREEZE_LAYERS,             
    )
    
    print("\n" + "="*50)
    print("Training completed!")
    print(f"Model saved to: {PROJECT_NAME}/{EXPERIMENT_NAME}")
    print("="*50)
    
    return results

def validate_model(DATA_YAML):

    best_model_path = f"{PROJECT_NAME}/{EXPERIMENT_NAME}/weights/best.pt"
    
    if not os.path.exists(best_model_path):
        print(f"Model not found at {best_model_path}")
        return
    
    print(f"\nValidating model: {best_model_path}")
    model = YOLO(best_model_path)
    
    metrics = model.val(data=DATA_YAML)
    
    print("\nValidation Results:")
    print(f"mAP50-95: {metrics.box.map:.4f}")
    print(f"mAP50: {metrics.box.map50:.4f}")
    print(f"Precision: {metrics.box.mp:.4f}")
    print(f"Recall: {metrics.box.mr:.4f}")
    
    return metrics

#%%
def test_on_image(image_path):
    
    best_model_path = f"{PROJECT_NAME}/{EXPERIMENT_NAME}/weights/best.pt"
    
    if not os.path.exists(best_model_path):
        print(f"Model not found at {best_model_path}")
        return
    
    print(f"\nTesting on image: {image_path}")
    model = YOLO(best_model_path)
    

    results = model(image_path)
    

    results[0].save(f"result_{os.path.basename(image_path)}")
    print(f"Result saved to: result_{os.path.basename(image_path)}")
    

    results[0].show()
    
    return results

#%%
if __name__ == "__main__":
    #train_results = train_yolo()
    
    #DATA_YAML = r"C:\Users\BiaDigi.com\Desktop\Candlestick-Pattern-Recognition\candelStick_dataset\dataset_test.yaml"

    validate_model(DATA_YAML)

    #test_on_image(r"C:\Users\BiaDigi.com\Desktop\Candlestick-Pattern-Recognition\candelStick_dataset\test\images\chart_6711.jpg")
# %%
