import cv2

img = cv2.imread("picture.jpg")
img = cv2.rectangle(img, (80, 80), (200, 110), (0, 0, 0), -1)
cv2.imshow("picture", img)
cv2.waitKey(0)
cv2.destroyAllWindows()
