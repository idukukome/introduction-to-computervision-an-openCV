import cv2



# load the image

image = cv2.imread('example.jpg')



# resize the window to a specific size without resizing the image

cv2.namedWindow('Loaded Image', cv2.WINDOW_NORMAL) #Create a resizable window

cv2.resizWindow('Loaded Image', 800, 500) # set the window sizw to 800x500 (width x height)



# Display the image in the resized window

cv2.imshow('Loaded Image', image)

cv2.waitKey(0) # wait for a key press

cv2.destroyAllWindows() # Close the window



# Print imagebproperties

print(f"Image dimensions: {image.shape}") #Height, Width, Channels