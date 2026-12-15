#!/usr/bin/env python
# coding: utf-8

# In[1]:


import cv2
image = cv2.imread("1.jpeg")
cv2.imshow("My First Image",image)
cv2.waitKey(0)
cv2.destroyAllWindows()


# In[12]:


img = cv2.imread("1.jpeg", cv2.IMREAD_GRAYSCALE)

print(img.shape)

cv2.imshow("My Second Image",img)
cv2.waitKey(0)
cv2.destroyAllWindows()


# In[2]:


import matplotlib.pyplot as plt
img = cv2.imread("1.png")
if image is not None:
    img_rgb = cv2.cvtColor(img,cv2.COLOR_BGR2RGB)

    plt.imshow(img_rgb)
    plt.axis("off")
    plt.show()


# In[14]:


import cv2

image = cv2.imread("1.jpeg")

height, width, channels = image.shape

print("Height:", height)
print("Width:", width)
print("Channels:", channels)


# In[15]:


import cv2

image = cv2.imread("1.png")

pixel = image[100, 200]

print("Pixel Value:", pixel)


# In[16]:


image[100,100] = [0,0,255]
cv2.imshow("Modified Image", image)
cv2.waitKey(0)
cv2.destroyAllWindows()


# In[17]:


img1 = cv2.imread("1.png")
cropped = image[100:400,100:400]
cv2.imshow("cropped Image",cropped)
cv2.waitKey(0)
cv2.destroyAllWindows()


# In[18]:


import cv2

image = cv2.imread("1.png")

resized = cv2.resize(image, (500, 300))

cv2.imshow("Resized Image", resized)

cv2.waitKey(0)
cv2.destroyAllWindows()


# In[22]:


import cv2
img = cv2.imread("1.png")
image = cv2.resize(img, (500, 300))
horizontal = cv2.flip(image,1)
vertical = cv2.flip(image,0)
both = cv2.flip(image, -1)
cv2.imshow("horizontal",horizontal)
cv2.imshow("vertical",vertical)
cv2.imshow("both",both)
cv2.waitKey(0)
cv2.destroyAllWindows()


# In[24]:


image = cv2.imread("1.png")

rotated = cv2.rotate(
    image,
    cv2.ROTATE_90_CLOCKWISE
)
cv2.imshow("Rotated Image", rotated)
cv2.waitKey(0)
cv2.destroyAllWindows()


# In[25]:


import cv2

image = cv2.imread("1.jpeg")

rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)


# In[26]:


image = cv2.imread("1.png")
gray = cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)
cv2.imshow("GrayScale Image",gray)
cv2.waitKey(0)
cv2.destroyAllWindows()


# In[28]:


image = cv2.imread("1.jpeg")
hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
cv2.imshow("HSV Image",hsv)
cv2.waitKey(0)
cv2.destroyAllWindows()


# In[29]:


img = cv2.imread("img_2.jpg")
blur = cv2.blur(img,(5,5))
cv2.imshow("Average Blur", blur)
cv2.waitKey(0)
cv2.destroyAllWindows()


# In[30]:


image = cv2.imread("img_2.jpg")
gaussian = cv2.GaussianBlur(image,(5,5),0)
cv2.imshow("Gaussian Blur", gaussian)
cv2.waitKey(0)
cv2.destroyAllWindows()


# In[31]:


import cv2

image = cv2.imread("img_2.jpg")

median = cv2.medianBlur(image, 5)

cv2.imshow("Median Blur", median)

cv2.waitKey(0)
cv2.destroyAllWindows()


# In[32]:


import cv2

image = cv2.imread("1.jpeg")

bilateral = cv2.bilateralFilter(image, 9, 75, 75)

cv2.imshow("Bilateral Filter", bilateral)

cv2.waitKey(0)
cv2.destroyAllWindows()


# In[3]:


import cv2
image = cv2.imread("img_2.jpg")
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
ret, threshold = cv2.threshold(
    gray,
    127,
    255,
    cv2.THRESH_BINARY
)
cv2.imshow("Threshold Image",threshold)
cv2.waitKey(0)
cv2.destroyAllWindows()


# In[7]:


import cv2
image = cv2.imread("img_2.jpg")
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
_, inverse = cv2.threshold(
    gray,
    127,
    255,
    cv2.THRESH_BINARY_INV
)
cv2.imshow("Threshold Image",inverse)
cv2.waitKey(0)
cv2.destroyAllWindows


# In[8]:


import cv2
image = cv2.imread("img_3.jpg")
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
adaptive = cv2.adaptiveThreshold(
    gray,
    255,
    cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
    cv2.THRESH_BINARY,
    11,
    2
)
cv2.imshow("Adaptive Threshold",adaptive)
cv2.waitKey(0)
cv2.destroyAllWindows()


# In[9]:


import cv2
image = cv2.imread("img_3.jpg")
gray = cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)
_, otsu = cv2.threshold(
    gray,
    0,
    255,
    cv2.THRESH_BINARY + cv2.THRESH_OTSU
)
cv2.imshow("otsu Threshold",otsu)
cv2.waitKey(0)
cv2.destroyAllWindows()


# In[10]:


import cv2

image = cv2.imread("1.png")

gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

edges = cv2.Canny(gray, 100, 200)

cv2.imshow("Canny Edges", edges)

cv2.waitKey(0)
cv2.destroyAllWindows()


# In[12]:


import cv2
image = cv2.imread("1.jpeg")
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

sobel_x = cv2.Sobel(
    gray, cv2.CV_64F, 1, 0, ksize=3
)
sobel_y = cv2.Sobel(
    gray, cv2.CV_64F, 0, 1, ksize=3
)
cv2.imshow("Sobel x", cv2.convertScaleAbs(sobel_x))
cv2.imshow("Sobel y", cv2.convertScaleAbs(sobel_y))
cv2.waitKey(0)
cv2.destroyAllWindows()


# In[13]:


import cv2

image = cv2.imread("1.png")

gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
laplacian = cv2.Laplacian(
    gray,
    cv2.CV_64F
)

laplacian = cv2.convertScaleAbs(laplacian)
cv2.imshow("Laplacian IMage",laplacian )

cv2.waitKey(0)
cv2.destroyAllWindows()


# In[14]:


import cv2
import numpy as np

kernel = np.ones((5, 5), np.uint8)


# In[15]:


erosion = cv2.erode(
    threshold,
    kernel,
    iterations=1
)


# In[16]:


dilation = cv2.dilate(
    threshold,
    kernel,
    iterations=1
)


# In[17]:


opening = cv2.morphologyEx(
    threshold,
    cv2.MORPH_OPEN,
    kernel
)


# In[18]:


closing = cv2.morphologyEx(
    threshold,
    cv2.MORPH_CLOSE,
    kernel
)


# In[25]:


import cv2

image = cv2.imread("img_3.jpg")

gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

_, threshold = cv2.threshold(
    gray, 127, 255, cv2.THRESH_BINARY
)

contours, hierarchy = cv2.findContours(
    threshold,
    cv2.RETR_EXTERNAL,
    cv2.CHAIN_APPROX_SIMPLE
)

output = image.copy()

cv2.drawContours(
    output,
    contours,
    -1,
    (0, 255, 0),
    2
)
for contour in contours:

    area = cv2.contourArea(contour)

    print("Area:", area)
for contour in contours:

    perimeter = cv2.arcLength(
        contour,
        True
    )

    print("Perimeter:", perimeter)
cv2.imshow("Contours", output)

cv2.waitKey(0)
cv2.destroyAllWindows()


# In[24]:


import cv2

image = cv2.imread("1.png")

gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

_, threshold = cv2.threshold(
    gray, 127, 255, cv2.THRESH_BINARY_INV
)

contours, _ = cv2.findContours(
    threshold,
    cv2.RETR_EXTERNAL,
    cv2.CHAIN_APPROX_SIMPLE
)

output = image.copy()

for contour in contours:

    area = cv2.contourArea(contour)

    if area < 100:
        continue

    perimeter = cv2.arcLength(contour, True)

    approx = cv2.approxPolyDP(
        contour,
        0.04 * perimeter,
        True
    )

    corners = len(approx)

    if corners == 3:
        shape = "Triangle"

    elif corners == 4:
        x, y, w, h = cv2.boundingRect(approx)

        ratio = w / float(h)

        if 0.95 <= ratio <= 1.05:
            shape = "Square"
        else:
            shape = "Rectangle"

    elif corners == 5:
        shape = "Pentagon"

    else:
        shape = "Circle / Other"

    cv2.drawContours(
        output, [approx], -1, (0, 255, 0), 2
    )

    x, y, w, h = cv2.boundingRect(approx)

    cv2.putText(
        output,
        shape,
        (x, y - 10),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.6,
        (0, 0, 255),
        2
    )

cv2.imshow("Shape Detection", output)

cv2.waitKey(0)
cv2.destroyAllWindows()


# In[30]:


import cv2
image = cv2.imread("img_3.jpg")
cv2.line(
    image,
    (50,50),
    (300,50),
    (255,0,0),
    3
)
cv2.rectangle(
    image,
    (100, 100),
    (300, 300),
    (0, 255, 0),
    3
)
cv2.circle(
    image,
    (200, 200),
    50,
    (0, 0, 255),
    3
)
cv2.putText(
    image,
    "OpenCV Tutorial",
    (50, 400),
    cv2.FONT_HERSHEY_SIMPLEX,
    1,
    (255, 255, 0),
    2
)
cv2.imshow("image",image)
cv2.waitKey(0)
cv2.destroyAllWindows()


# In[32]:


import cv2
import matplotlib.pyplot as plt

image = cv2.imread("1.png")
gray = cv2.cvtColor(
    image,
    cv2.COLOR_BGR2GRAY
)
hist = cv2.calcHist(
    [gray],
    [0],
    None,
    [256],
    [0,256]
)
plt.plot(hist)
plt.title("Image Histogram")
plt.xlabel("Pixel intensity")
plt.ylabel("Frequency")
plt.show()


# In[33]:


import cv2

image = cv2.imread("img_2.jpg")

gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

equalized = cv2.equalizeHist(gray)

cv2.imshow("Original", gray)
cv2.imshow("Equalized", equalized)

cv2.waitKey(0)
cv2.destroyAllWindows()


# In[2]:


import cv2
cap = cv2.VideoCapture("s1.mp4")
while cap.isOpened():
    ret,frame = cap.read()
    if not ret:
        break
        cv2.imshow("Video",frame)

        if cv2.waitKey(25) & 0xFF == ord('q'):
            break
cap.release()
cv2.destroyAllWindows()


# In[ ]:




