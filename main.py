import cv2

img = cv2.imread("picture.jpg")

cv2.imshow("picture", img)
cv2.waitKey(0)
cv2.destroyAllWindows()
