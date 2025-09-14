"""usuage:
on first run ,a pop up window will open named as setup ,dont change camera orientation at any condition
press space to confirm background,make sure that after setup there should be no item displacement in setup image
 ,new items can be added

after this in input pop up image video click the colored object which you want to make transparent
output will be in output video file
"""

picked={"x":None,"y":None,"r":0,"g":0,"b":0}
def onMouse(event,x,y,flags,param):
    if event==cv2.EVENT_LBUTTONDOWN:
        b,g,r=f[y,x]
        picked.update({"x":x,"y":y,"r":r,"g":g,"b":b})
        
import cv2
import numpy as np
video=cv2.VideoCapture(0)
x_ax=400
y_ax=400
while video.isOpened():
    b,f=video.read() 
    y_ax,x_ax,_=f.shape 
    cv2.imwrite("background.jpg",f)
    cv2.imshow("setup",f)
    if (cv2.waitKey(1)&0xff==ord(" ")):
        break
cv2.destroyAllWindows()
video.release()
video=cv2.VideoCapture(0)
back_img=cv2.imread("background.jpg")
back_img=cv2.resize(back_img,(x_ax,y_ax))
while video.isOpened():
    b,f=video.read()
    f=cv2.resize(f,(x_ax,y_ax))
    cv2.imshow("input",f)
    cs=f
    cv2.setMouseCallback("input",onMouse)
    print(picked["b"],picked["g"],picked["r"])
    color_to_subtract = np.array([picked["b"], picked["g"], picked["r"]])
    lower_bound = color_to_subtract - 40  
    upper_bound = color_to_subtract + 40  
    lower_bound = np.clip(lower_bound, 0, 255)
    upper_bound = np.clip(upper_bound, 0, 255)
    mask = cv2.inRange(cs, lower_bound, upper_bound)
    cs[mask > 0] = [255, 255, 255]
    white_mask = cv2.inRange(cs, np.array([255, 255, 255]), np.array([255, 255, 255]))
    non_white=cv2.bitwise_not(white_mask)
    cs = np.clip(cs, 0, 255).astype(np.uint8)
    cs=cv2.resize(cs,(x_ax,y_ax))
    xx2=cv2.bitwise_and(f,cs,mask=non_white)
    x1=cv2.bitwise_and(back_img,cs,mask=white_mask)
    cs=cv2.add(x1,xx2)
    cv2.imshow("output",cs)
    if cv2.waitKey(1)&0xff==ord(" "):
        break
cv2.destroyAllWindows()
video.release()    