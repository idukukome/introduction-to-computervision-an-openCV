import cv2



# load the image

image = cv2.imread('example.jpg')



# convert the image to grayscale

gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)





resized_image = cv2.resize(gray_image, (224,224))



#Display the resized grayscale image in a single window

cv2.imshow('Processed Image', resized_image)



# wait for a key press

key = cv2.waitKey(0) #waiyt indefinetely for a key press



#check if the "s" key was pressed (ASCII for 's' is 83)

if key == ord('s'):

    # save the preprocessed image when "s" is pressed

    cv2.imwrite('grayscale_resized_image.jpg', resized_image)

    print("Image saved as grayscale_resized_image.jpg")

else:

    print("Image not saved")



# close the window

cv2.destroyAllWindows()



#print processed image properties

print(f"Processed Image Dimension: {resized_image.shape}")