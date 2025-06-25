import torch
import torchvision
from torchvision.models.detection import (
    fasterrcnn_resnet50_fpn_v2,
    FasterRCNN_ResNet50_FPN_V2_Weights,
    fasterrcnn_resnet50_fpn,
    FasterRCNN_ResNet50_FPN_Weights,
)
from app.services.nn.config import models_path, model_name
import os
from app.utils.logger import setup_logger

logger = setup_logger('nn_open')
def open_resnet_model(
    model_name: str | None = None, 
    use_v1: bool = False,
):

    device = torch.device(
        "cuda" if torch.cuda.is_available() else 
        "mps" if torch.backends.mps.is_available() else 
        "cpu"
    )
    
    if use_v1:
        # weights = FasterRCNN_ResNet50_FPN_Weights.DEFAULT
        model = fasterrcnn_resnet50_fpn(weights=None)
    else:
        # weights = FasterRCNN_ResNet50_FPN_V2_Weights.DEFAULT
        # model = fasterrcnn_resnet50_fpn_v2(weights=weights)

        model = fasterrcnn_resnet50_fpn_v2(weights=None)
    
    in_features = model.roi_heads.box_predictor.cls_score.in_features
    model.roi_heads.box_predictor = (
        torchvision.models.detection.faster_rcnn.FastRCNNPredictor(
            in_features, num_classes=5
        )
    )

    if not os.path.isabs(model_name):
        model_path = os.path.join(models_path, model_name)

    checkpoint = torch.load(model_path, map_location=device)
    model.load_state_dict(checkpoint['model_state_dict'])
    
    model.to(device)
    return model

model = None
def get_model():
    from app.services.nn.nn_open import open_resnet_model
    import torch
    global model
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    if model is None:
        model = open_resnet_model(model_name, use_v1=False)
        model.to(device)
        model.eval()
    return model, device
