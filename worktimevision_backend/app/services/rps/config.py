import os

FONTPATH='app/services/rps/resources/fonts'
IMAGEPATH='app/services/rps/resources/images'
SAVEPATH='app/services/rps/saves'
fonts = {font:f'{FONTPATH}/{font}' for font in os.listdir(FONTPATH)}
images = {image:f'{IMAGEPATH}/{image}' for image in os.listdir(IMAGEPATH)}

print(fonts, images)