models_path = 'app/services/nn/models'
labels_captions = {
    0: "Room is empty",
    1: "Person is standing/walking",
    2: "Person is sitting",
    3: "People are talking",
    4: "Person in room has fallen",
}

colors =   {
            0: (0, 0, 255),
            1: (0, 255, 0),
            2: (255, 0, 0),
            3: (255, 255, 0),
            4: (0, 255, 255),
            }

model_name = 'faster_rcnn.pth'

error_msg = 'NO IMAGE FROM CAMERA'

from app.services.nn.nn_open import open_resnet_model
import torch
model = open_resnet_model(model_name, use_v1=False)
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
model.to(device)
model.eval()
