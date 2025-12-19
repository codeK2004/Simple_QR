import qrcode

url = input("Enter the URL: ").strip()

file_path = "/Users/steffaniegrace/Desktop/QR/Generated_QR/QRqrcode.png"

qr = qrcode.QRCode()
qr.add_data(url)

img = qr.make_image() 
img.save(file_path)

print("QR code was generated successfully!")
