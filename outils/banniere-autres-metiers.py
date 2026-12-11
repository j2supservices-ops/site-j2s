# Fabrique banniere-mail-autres-metiers.jpg a partir de banniere-mail-prospection.jpg
# (meme bandeau, sans le camion). Usage : python3 outils/banniere-autres-metiers.py
import os
from PIL import Image, ImageDraw, ImageFont

ici = os.path.dirname(os.path.abspath(__file__))
racine = os.path.dirname(ici)
src = Image.open(os.path.join(racine, "banniere-mail-prospection.jpg")).convert("RGB")

def police(chemins, taille):
    for c in chemins:
        if os.path.exists(c):
            return ImageFont.truetype(c, taille)
    return ImageFont.load_default()

POPPINS = ["/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"]
INTER = ["/usr/share/fonts/opentype/inter/Inter-Regular.otf", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]

im = Image.new("RGB", (1200, 400), (44, 68, 54))
im.paste(src.crop((0, 0, 244, 400)), (0, 0))
d = ImageDraw.Draw(im)
d.rectangle((244, 0, 249, 400), fill=(39, 57, 45))
x = 320
d.text((x, 78), "Ce qui doit être fait,", font=police(POPPINS, 42), fill=(255, 255, 255))
d.text((x, 130), "mais pas forcément par vous.", font=police(POPPINS, 42), fill=(240, 190, 130))
d.text((x, 212), "Vous gardez la main, et votre temps", font=police(INTER, 25), fill=(225, 232, 226))
d.text((x, 246), "pour vos clients et votre métier.", font=police(INTER, 25), fill=(225, 232, 226))
d.text((x, 318), "j2s-services.fr", font=police(POPPINS, 27), fill=(255, 255, 255))
sortie = os.path.join(racine, "banniere-mail-autres-metiers.jpg")
im.save(sortie, quality=90)
print(sortie)
