import qrcode

n = "123456789012"

code = qrcode.make(n)

code.save('my_qrcode.png')

