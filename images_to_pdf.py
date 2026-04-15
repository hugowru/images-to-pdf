from PIL import Image
# Images files
image_files = ["image_test_1.jpg", "image_test_2.jpg", "image_test_3.jpg"]
images = []
for file in image_files:
    img = Image.open(file)
# Converting to RGB
    if img.mode in ("RGBA", "P"):
        img = img.convert("RGB")
    images.append(img)
# Saving all images into one PDF
images[0].save(
    "merged_file.pdf",
    save_all=True,
    append_images=images[1:]
)