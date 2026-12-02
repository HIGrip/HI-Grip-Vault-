# Maakt de scantextuur schoon wit: grijswaarde (sok is alleen wit/zwart, dus kleurruis eruit),
# levels 24..172 -> 12..236 met gamma 0.86 (middentonen lichter), daarna verscherpen.
# Gebruik: python textuur.py Sockhighres_1.jpg uit/Sockhighres_1.jpg
import sys
from PIL import Image, ImageFilter
import numpy as np
a = np.asarray(Image.open(sys.argv[1]).convert('RGB')).astype(np.float32)
x = np.clip((a.mean(2) - 24) / (172 - 24), 0, 1) ** 0.86
img = Image.fromarray((12 + x * (236 - 12)).astype(np.uint8), 'L')
img = img.filter(ImageFilter.UnsharpMask(radius=1.6, percent=110, threshold=1))
img.convert('RGB').save(sys.argv[2], quality=95)
