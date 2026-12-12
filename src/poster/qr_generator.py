import qrcode


# Define the url
url = "https://github.com/Shillianne/EIPose.git"

# Define the QR code
qr = qrcode.QRCode(
    version = None,
    error_correction = qrcode.constants.ERROR_CORRECT_H,
    box_size = 10,
    border = 4,

)
# Set url and build
qr.add_data(url)
qr.make(fit=True)

# Save image
img = qr.make_image(fill_color="black", back_color = "#f4f6f7")
img.save("repository_qr.png")