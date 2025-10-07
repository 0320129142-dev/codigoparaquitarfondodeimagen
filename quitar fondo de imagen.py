from rembg import remove
from PIL import Image
input_path = 'jerome-powell.jpg'
output_path = 'jerome-powell.png'
inp = Image.open(input_path)
output = remove(inp)
output.save(output_path)
img_result = Image.open(output_path)
img_result.show()