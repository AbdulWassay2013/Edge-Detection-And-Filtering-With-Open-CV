import cv2
import numpy as np
import matplotlib.pyplot as plt

#function to display an image
def display_image(title,image):
    plt.figure(figsize = (8,8))
    if len(image.shape) == 2:
        plt.imshow(image,cmap = "gray")
    else:
        plt.imshow(cv2.cvtColor(image,cv2.COLOR_BGR2RGB))
    plt.title(title)
    plt.axis("off")
    plt.show()
#activity for edge detection and filtering
def edge_detection(image_path):
    image = cv2.imread(image_path)
    if image is None:
        print("Error")
        return
    #convert to grayscale
    gray_image = cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)
    display_image("Original Gray Scale image",gray_image)
    print("Select An Option")
    print("1.Sobel Edge Detection")
    print("2.Canny Edge Detection")
    print("3.Laplacian Edge Detection")
    print("4.Gaussian Smoothing")
    print("5.Median filtering")
    print("6.Exit")
    while True:
        choice = input("Enter Your Choice 1 to 6: ")
        if choice == "1":
            sobel_x = cv2.Sobel(gray_image,cv2.CV_64F,1,0,ksize = 3)
            sobel_y = cv2.Sobel(gray_image,cv2.CV_64F,0,1,ksize = 3)
            combine_sobel = cv2.bitwise_or(sobel_x.astype(np.uint8),sobel_y.astype(np.uint8))
        elif choice == "2":
            print("Adjust threshold for Canny(default 100 and 200)")
            lower = int(input("Enter Lower Threshold"))
            upper = int(input("Enter upper Threshold"))
            edges = cv2.Canny(gray_image,lower,upper)
            display_image("Canny Edge detection",edges)
        elif choice == "3":
            laplacian = cv2.Laplacian(gray_image,cv2.CV_64F)
            display_image("laplacian Edge detection",np.abs(laplacian).astype(np.uint8))
        elif choice == "4":
            kernel = int(input("Enter kernel Size(Odd Number) "))
            p = cv2.GaussianBlur(image,(kernel,kernel),0)
            display_image("Gaussian Image",p)
        elif choice == "5":
            kernel = int(input("Enter kernel Size(Odd Number) "))
            m = cv2.medianBlur(image,kernel)
            display_image("Median Image",m)
        elif choice == "6":
            print("Exiting")
            break
        else:
            print("Invalid Choice")
edge_detection("example (1) (1).jpg")