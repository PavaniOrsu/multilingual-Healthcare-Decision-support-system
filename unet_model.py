import torch
import cv2
import numpy as np

from attention_unet import BetterUNet

model = BetterUNet()
model.load_state_dict(torch.load("unet.pth", map_location="cpu"))
model.eval()


def predict_mask(image_path):

    img = cv2.imread(image_path, 0)

    img = cv2.resize(img, (256, 256))

    img = img / 255.0

    tensor = torch.tensor(img).unsqueeze(0).unsqueeze(0).float()

    with torch.no_grad():
        pred = model(tensor)

    mask = pred.squeeze().numpy()
    mask = (mask > 0.5).astype("uint8") * 255

    return mask