import cv2 
import numpy as np

def pixelval(Pix,r1,s1,r2,s2):
    if (0 <= Pix and Pix <= r1):
        return (s1/r1)*Pix
    elif (r1 < Pix and Pix <= r2):
        return ((s2-s1)/(r2-r1))*(Pix-r1)+s1
    else:
        return ((255-s2)/(255-r2))*(Pix-r2)+s2
    
img = cv2.imread('mona_lisa.jpeg')

r1 = 70
s1 = 0
r2 = 140
s2 = 255

pixelval_vec = np.vectorize(pixelval)
gamma_correction = pixelval_vec(img,r1,s1,r2,s2)
cv2.imwrite('mona_lisa_contrast_stretching.jpeg', gamma_correction)