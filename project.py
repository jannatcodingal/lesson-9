import cv2
import matplotlib.pyplot as plt

image_path = 'example.jpg'
image = cv2.imread(image_path)
image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
height, width, _ = image_rgb.shape

# Draw rectangles
rect1_width, rect1_height = 150, 150
top_left1 = (20, 20)
bottom_right1 = (top_left1[0] + rect1_width, top_left1[1] + rect1_height)
cv2.rectangle(image_rgb, top_left1, bottom_right1, (0, 255, 255), 3)
rect2_width, rect2_height = 200, 150
top_left2 = (width - rect2_width - 20, height - rect2_height - 20)
bottom_right2 = (top_left2[0] + rect2_width, top_left2[1] + rect2_height)
cv2.rectangle(image_rgb, top_left2, bottom_right2, (255, 0, 255), 3)

# Draw centers and connecting line
center1_x = top_left1[0] + rect1_width // 2
center1_y = top_left1[1] + rect1_height // 2
center2_x = top_left2[0] + rect2_width // 2
center2_y = top_left2[1] + rect2_height // 2

# Add text labels
font = cv2.FONT_HERSHEY_SIMPLEX
# Add new arrows as requested
# Arrow 1: From bottom right edge to top left point
arrow1_start = (width - 10, height - 10)  # Bottom right edge
arrow1_end = (10, 10)  # Top left point
cv2.arrowedLine(image_rgb, arrow1_start, arrow1_end, (255, 0, 0), 3, tipLength=0.05)

# Arrow 2: From bottom left edge to top right point
arrow2_start = (10, height - 10)  # Bottom left edge
arrow2_end = (width - 10, 10)  # Top right point
cv2.arrowedLine(image_rgb, arrow2_start, arrow2_end, (0, 0, 255), 3, tipLength=0.05)

# Add text label for arrows
arrows_text_position = (width // 2 - 50, height - 30)
cv2.putText(image_rgb, 'Arrows', arrows_text_position, font, 0.8, (255, 255, 255), 2, cv2.LINE_AA)

# Display the image
plt.figure(figsize=(12, 8))
plt.imshow(image_rgb)
plt.title("Annotated Image with Regions, Centers, and Diagonal Arrows")
plt.axis('off')
plt.show()