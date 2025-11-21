import qrcode

data=input("Enter any text or url: ").strip()
filename=input("Enter filename ").strip()

code=qrcode.QRCode(border=4 , box_size=10)
code.add_data(data)
image=code.make_image(fill_color='black' , back_color='white')
image.save(filename)
print(f"Qr code saved as {filename}")
