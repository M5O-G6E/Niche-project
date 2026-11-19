import qrcode
from PIL import Image

URL = "https://m5o-g6e.github.io/Niche-project/invite.html"
LOGO = "apple-touch-icon.png"
SORTIE = "qr-niche-invite.png"

qr = qrcode.QRCode(
    error_correction=qrcode.constants.ERROR_CORRECT_H,
    box_size=20,
    border=4,
)

qr.add_data(URL)
qr.make(fit=True)
img = qr.make_image(fill_color="black", back_color="white").convert("RGBA")

# Logo redimensionné à ~22 % de la largeur du QR
logo = Image.open(LOGO).convert("RGBA")
taille = int(img.size[0] * 0.22)
logo.thumbnail((taille, taille))

# Pastille blanche derrière le logo pour garder le QR lisible
marge = 16
fond = Image.new("RGBA", (logo.size[0] + marge * 2, logo.size[1] + marge * 2), "white")
x = (img.size[0] - fond.size[0]) // 2
y = (img.size[1] - fond.size[1]) // 2
img.paste(fond, (x, y))
img.paste(logo, (x + marge, y + marge), logo)

img.save(SORTIE)
print("QR code créé :", SORTIE)