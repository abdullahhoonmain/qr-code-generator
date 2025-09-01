import pyqrcode
import png
from pyqrcode import QRCode

print("Start")
url= 'https://www.numl.edu.pk/'

qr = pyqrcode.create(url)

qr.svg('myqr.svg', scale = 8)
qr.png('myqr.png', scale = 6)


print("Done")