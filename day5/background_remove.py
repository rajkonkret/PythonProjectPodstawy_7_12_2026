# https://colab.research.google.com/drive/13RkD0e7W6oHqD0bK4z_t9Z8Cic7rJgCR#scrollTo=7cR1Pq_bS_cf
from rembg import remove
# pip install "rembg[cpu]"
from PIL import Image

input_path = 'img.png'

output_path = 'out.png'

inp = Image.open(input_path)

output = remove(inp)
output.save(output_path)
