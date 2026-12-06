import qrcode

url = input("enter url :")
qr = qrcode.make(url)
qr.save("QRCODE.png")
print("qr code generated")