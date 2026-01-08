import cv2

img = cv2.imread("picture.jpg")
img = cv2.rectangle(img, (80, 80), (200, 110), (0, 0, 0), -1)
cv2.putText(img,"TOP SECRET",(200,360),cv2.FONT_HERSHEY_SIMPLEX,0.5,(0,0,255),2)
cv2.imshow("picture", img)
cv2.waitKey(0)
cv2.destroyAllWindows()
