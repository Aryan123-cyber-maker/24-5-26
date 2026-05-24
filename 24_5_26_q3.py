import cv2

img = cv2.imread('mona_lisa.jpeg')

bilitation = cv2.bilateralFilter(img, 9, 75, 75)

cv2.imwrite('mona_lisa_bilateral.jpeg', bilitation)
