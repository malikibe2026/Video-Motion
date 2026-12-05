from PIL import Image, ImageFilter, ImageOps, ImageEnhance
P="panels/p%02d.png"
O="/home/user/Video-Motion/video/dakwah-usia-muda/assets/img/"
crops={"s1":(1,(445,0,889,445)),"s2":(2,(27,0,527,445)),"s3":(3,(350,0,889,426)),
"s4":(4,(370,0,889,426)),"s5":(5,(400,0,889,451)),"s6":(7,(55,0,320,260)),
"s7":(6,(0,0,500,451)),"s9":(9,(0,0,390,594)),"s10":(8,(0,0,480,434)),"s11":(10,(0,0,370,594))}
for k,(p,box) in crops.items():
    im=Image.open(P%p).convert("RGB").crop(box)
    f=1100/im.size[1] if k not in("s9","s11") else 1500/im.size[1]
    if k=="s6": f=3.0
    big=im.resize((round(im.size[0]*f),round(im.size[1]*f)),Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=2.2,percent=70,threshold=2))
    big.save(O+k+".jpg",quality=92)
    bg=im.resize((270,480) if True else im.size,Image.LANCZOS)
    bg=ImageOps.fit(im,(216,384),Image.LANCZOS).filter(ImageFilter.GaussianBlur(9)).resize((1080,1920),Image.BICUBIC).filter(ImageFilter.GaussianBlur(6))
    bg=ImageEnhance.Brightness(bg).enhance(0.42); bg.save(O+k+"-bg.jpg",quality=85)
    print(k,big.size)
g=ImageOps.grayscale(Image.open(O+"s6.jpg")).convert("RGB"); ImageEnhance.Contrast(g).enhance(0.9).save(O+"s6-grey.jpg",quality=92)
