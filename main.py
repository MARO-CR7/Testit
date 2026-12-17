# import cv2
# import numpy

# image = cv2.imread("Black_Clover.PNG")
# hsv_image = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

# value_adjustment = int(input("Enter the value adjustment amount: "))

# value_Channel = hsv_image[:,:, 1]

# value_Channel = numpy.clip(value_Channel + value_adjustment, a_min=0, a_max=179)
# hsv_image[:,:,2] = value_Channel

# modified_image = cv2.cvtColor(hsv_image, cv2.COLOR_HSV2BGR)

# cv2.imshow("original image", image)
# cv2.imshow("Modified Value Image", modified_image)
# cv2.waitKey(0)
# cv2.destroyAllWindows()



# def rle_encoding(data):
#     encoding = ""
#     count = 1
#     prev_char = ""

#     if not data:
#         return ""

#     for i in data:
#         if i != prev_char:
#             if prev_char:
#                 encoding += str(count) + prev_char

#             count = 1
#             prev_char = i
#         else:
#             count += 1

#     encoding += str(count) + prev_char
#     return encoding
# data = "AAAABBBCCD"
# print(rle_encoding(data))


# def rle_decoding(data):
#     decoding = ""
#     count = ""

#     for i in data:
#         if i.isdigit() :
#             count += i
#         else:
#             decoding += i * int(count)
#             count = ""

#     return decoding
# data = "4A3B2C1D"
# print(rle_decoding(data))


# import cv2
# import numpy as np

# image = np.ones((500, 500, 3), dtype=np.uint8) * 255


# cv2.rectangle(image, (100, 100), (400, 400), (0, 255, 0), -1)
# cv2.line(image, (300, 30), (300, 470), (255, 0, 0), 5)
# cv2.line(image, (80, 50), (490, 460), (0, 0, 255), 5)

# matrix = cv2.getRotationMatrix2D((image.shape[1] // 2, image.shape[0] // 2), 45, 1.0)
# rotated = cv2.warpAffine(image, matrix, (image.shape[1], image.shape[0]))

# cv2.imshow("Original Image", image)
# cv2.imshow("Rotated Image", rotated)
# cv2.waitKey(0)
# cv2.destroyAllWindows()


# import cv2
# import numpy as np
# from scipy.signal import wiener

# image = cv2.imread("Black_Clover.PNG", cv2.IMREAD_GRAYSCALE)

# filtered = wiener(image.astype(np.float32), mysize=(5, 5))
# filtered = np.clip(filtered, 0, 255).astype(np.uint8) * 1

# cv2.imshow("original", image)
# cv2.imshow("Wiener Filtered", filtered)

# cv2.waitKey(0)
# cv2.destroyAllWindows()

import cv2
import numpy
import matplotlib.pyplot as plt
from skimage.feature import local_binary_pattern

image = cv2.imread("Black_Clover.PNG", cv2.IMREAD_GRAYSCALE)

redius = 1
n_points = 8 * redius

lbp = local_binary_pattern(image, n_points, redius, method="uniform")

lbp_hist, _ = numpy.histogram(lbp.ravel(), bins= numpy.arange(0, n_points + 3))

lbp_hist = lbp_hist.astype(float)
lbp_hist /= (lbp_hist.sum() + 1e-6)

fig, axis = plt.subplots(1, 2, figsize=(12, 6))

axis[0].imshow(image)
axis[0].set_title("Original Image")
axis[0].axis("off")

axis[1].imshow(lbp)
axis[1].set_title("lbp Image")
axis[1].axis("off")

plt.figure(figsize=(8, 6))
plt.bar(numpy.arange(0, len(lbp_hist)), lbp_hist, color= "black")
plt.show()