import qrcode
from pathlib import Path

BASE_URL = "https://gazzifu.github.io/sprachschaetze-w26-gfmmxyz/"

# Seiten und zugehörige Dateinamen
PAGES = {
    "startseite": "",
    "tokipona": "#tokipona",
    "piraha": "#piraha",
    "silbo": "#silbo",
    "tokpisin": "#tokpisin",
    "kelen": "#kelen",
    "archi": "#archi",
}

# Ausgabeordner neben dem Skript
OUTPUT_DIR = Path(__file__).resolve().parent / "qr_codes"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

for name, fragment in PAGES.items():
    url = BASE_URL + fragment

    qr = qrcode.QRCode(
        version=None,
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=20,
        border=4,
    )

    qr.add_data(url)
    qr.make(fit=True)

    image = qr.make_image(
        fill_color="black",
        back_color="white",
    )

    file_path = OUTPUT_DIR / f"{name}.png"
    image.save(file_path)

    print(f"Erstellt: {file_path}")

print(f"\nFertig! {len(PAGES)} QR-Codes erstellt.")
print(f"Ausgabeordner: {OUTPUT_DIR}")