import socket
import qrcode
from pathlib import Path


def get_local_ip():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

    try:
        s.connect(("8.8.8.8", 80))
        return s.getsockname()[0]
    finally:
        s.close()


def main():
    ip = get_local_ip()
    url = f"http://{ip}:5000"

    print(f"Generazione QR per: {url}")

    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=12,
        border=4,
    )

    qr.add_data(url)
    qr.make(fit=True)

    img = qr.make_image(
        fill_color="#1a0a00",
        back_color="white"
    )

    out = Path("static") / "qrcode.png"
    out.parent.mkdir(exist_ok=True)

    img.save(out)

    print(f"QR salvato in: {out}")


if __name__ == "__main__":
    main()