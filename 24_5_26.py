import cv2
import numpy as np

img = cv2.imread('mona_lisa.jpeg')

for gamma in [0.1,0.5,1.0,1.5,2.0]:
    gamma_correction = np.array(255*(img/255)**gamma, dtype='uint8')
    
    
cv2.imwrite(f'mona_lisa_gamma_{gamma}.jpeg', gamma_correction)