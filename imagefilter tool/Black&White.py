from PIL import Image, ImageFilter
input_path = "venkateshwaraswamy.jpg"
output_path = "output_bw1.jpg"
image = Image.open(input_path).convert("L")
sharpened_image = image.filter(ImageFilter.SHARPEN)
sharpened_image.save(output_path)
print(f" Black&White image saved at: {output_path}")
print("ImageFilterTool\nUsername:lokeshdasarla")

