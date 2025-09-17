import cv2
from tkinter import Tk, filedialog
import matplotlib.pyplot as plt
from matplotlib.widgets import Slider
import numpy as np

# Hide Tkinter main window
Tk().withdraw()

# Opening file dialog to select the image to be enhanced, file format consist of .jpg, .jpeg, .png, and .bmp
path = filedialog.askopenfilename(
    title="Select an image", 
    filetypes=[("Image files", "*.jpg *.jpeg *.png *.bmp")]
)

# Loading image for the image enhancement usage
image = cv2.imread(path)
if image is None:
    raise FileNotFoundError("No image selected or file not found!")

# Convert to RGB so Matplotlib can see the image colors properly
image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

# Creating figure with space for sliders
fig, ax = plt.subplots()
plt.subplots_adjust(left=0.25, bottom=0.25)
img_display = plt.imshow(image_rgb)
plt.axis("off")
plt.title("Adjust Brightness & Contrast")

# Slider axes
ax_bright = plt.axes([0.25, 0.1, 0.65, 0.03])
ax_contrast = plt.axes([0.25, 0.15, 0.65, 0.03])

# Sliders (Initial values: 0 Brightness, 1 Contrast)
s_bright = Slider(ax_bright, "Brightness", -100, 100, valinit=0)
s_contrast = Slider(ax_contrast, "Contrast", 0.1, 3.0, valinit=1.0)

# Updating function everytime the slider is adjusted
def update(val):
    brightness = s_bright.val
    contrast = s_contrast.val
    adjusted = cv2.addWeighted(image, contrast, np.zeros(image.shape, image.dtype), 0, brightness)
    adjusted_rgb = cv2.cvtColor(adjusted, cv2.COLOR_BGR2RGB)
    img_display.set_data(adjusted_rgb)
    fig.canvas.draw_idle()

# Makes it so the value for brightness and contrast can be updated real-time
s_bright.on_changed(update)
s_contrast.on_changed(update)

# To show the result of the image enhancement
plt.show()
