import cv2
import numpy as np

# img = cv2.imread('winnie.png')
img = cv2.imread('cameraman.tif')


# Convert to grayscale
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Apply GaussianBlur to reduce noise
blurred = cv2.GaussianBlur(gray, (9, 9), 0)

cv2.imshow('Blurred Image', gray)
cv2.waitKey(0)

# _, thresh = cv2.threshold(blurred, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)

# cv2.imshow('Thresholded Image', thresh)
# cv2.waitKey(0)

# contours, hierarchy = cv2.findContours(thresh, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
# filtered_contours = []
# for i, contour in enumerate(contours):
#     # Si le contour a un parent (hierarchy[0][i][3] != -1), on le garde
#     # Cela exclut le contour de l'image entière qui n'a pas de parent
#     if hierarchy[0][i][3] != -1:
#         filtered_contours.append(contour)
# img_contour = cv2.drawContours(img, filtered_contours, -1, (240, 0, 159), 2)
# cv2.imshow('Contours', img_contour)
# cv2.waitKey(0)

canny = cv2.Canny(blurred, 170, 250)

cv2.imshow('Canny Edge Detection', canny)
cv2.waitKey(0)

contours, hierarchy = cv2.findContours(canny, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
# filtered_contours = []
# for i, contour in enumerate(contours):
#     # Si le contour a un parent (hierarchy[0][i][3] != -1), on le garde
#     # Cela exclut le contour de l'image entière qui n'a pas de parent
#     if hierarchy[0][i][3] != -1:
#         filtered_contours.append(contour)
img_contour = cv2.drawContours(img, contours, -1, (240, 0, 159), 2)
cv2.imshow('Contours 2', img_contour)
cv2.waitKey(0)

cv2.destroyAllWindows()