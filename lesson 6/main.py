import cv2
import os
from PIL import Image
os.chdir("C:/Users/anind/OneDrive/Desktop/Python/Open cv/lesson 6/images")
path = "C:/Users/anind/OneDrive/Desktop/Python/Open cv/lesson 6/images"
min_height = 0
min_width = 0
number_of_images = len(os.listdir('.'))
for file in os.listdir('.'):
    img = Image.open(os.path.join(path,file))
    width,height = img.size
    min_width = min_width+width
    min_height = min_height + height
min_width = min_width//number_of_images
min_height = min_height//number_of_images
print(min_width)
print(min_height)
for file in os.listdir('.'):
    if file.endswith('.jpg') or file.endswith('.jpeg') or file.enswith('.png'):
        img = Image.open(os.path.join(path,file))
        width, height = img.size
        imgResized = img.resize((min_width,min_height),Image.Resampling.LANCZOS)
        imgResized.save(file,'JPEG',quality = 95)
def videogenerator():
    video_name = 'vid.avi'
    os.chdir("C:/Users/anind/OneDrive/Desktop/Python/Open cv/lesson 6/images")
    images = []
    for img in os.listdir('.'):
        if img.endswith ('.jpg') or img.endswith('.jpeg') or img.endswith('.png'):
            images.append(img)
    print(images)
    frame = cv2.imread(os.path.join('.',images[0]))
    height,width,layers = frame.shape
    video = cv2.VideoWriter(video_name,0,1,(width,height))
    for img in images:
        video.write(cv2.imread(os.path.join('.',img)))
    cv2.destroyAllWindows()
    video.release()
videogenerator()