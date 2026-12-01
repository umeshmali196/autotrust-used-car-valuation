from pathlib import Path
import sqlite3

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "tools" / "paper_assets"
DB = ROOT / "backend" / "database.db"


def font(size, bold=False):
    try:
        return ImageFont.truetype("arialbd.ttf" if bold else "arial.ttf", size)
    except OSError:
        return ImageFont.load_default()


def centered(draw, box, text, fnt, fill="#102a43"):
    left, top, right, bottom = box
    draw.text((left + (right-left-draw.textlength(text, font=fnt))/2, top + (bottom-top-(fnt.getbbox(text)[3]-fnt.getbbox(text)[1]))/2), text, font=fnt, fill=fill)


def chart(path, title, labels, values, note):
    w, h = 1500, 700
    im = Image.new("RGB", (w, h), "white")
    d = ImageDraw.Draw(im)
    d.text((55, 40), title, fill="#0b3142", font=font(31, True))
    d.text((55, 85), note, fill="#52606d", font=font(18))
    left, top, bottom, right = 145, 170, 570, 1430
    d.line((left, top, left, bottom), fill="#829ab1", width=3)
    d.line((left, bottom, right, bottom), fill="#829ab1", width=3)
    max_v = max(values) or 1
    colours = ["#167d9a", "#2f855a", "#d69e2e", "#805ad5", "#c05621"]
    width = 140; gap = (right-left-len(values)*width)/(len(values)+1)
    for idx, (label, value) in enumerate(zip(labels, values)):
        x = left + gap + idx*(width+gap)
        bh = (bottom-top-35)*value/max_v
        d.rounded_rectangle((x, bottom-bh, x+width, bottom), radius=10, fill=colours[idx % len(colours)])
        text = str(value)
        d.text((x+(width-d.textlength(text,font=font(24,True)))/2, bottom-bh-34), text, fill="#102a43", font=font(24,True))
        centered(d, (x-25, bottom+20, x+width+25, bottom+75), label, font(19))
    d.text((55, 635), "Development snapshot only — not an evaluation dataset and not evidence of market performance.", fill="#7b341e", font=font(18))
    im.save(path)


def main():
    ASSETS.mkdir(exist_ok=True)
    conn = sqlite3.connect(DB)
    counts = [conn.execute(f"select count(*) from {t}").fetchone()[0] for t in ["users", "predictions", "listings"]]
    fuel = conn.execute("select coalesce(fuel, 'Unknown'), count(*) from predictions group by coalesce(fuel, 'Unknown') order by count(*) desc").fetchall()
    conn.close()
    chart(ASSETS / "platform_snapshot.png", "AutoTrust development database snapshot", ["Users", "Valuations", "Listings"], counts, "Counts obtained from the local SQLite database at document-generation time.")
    chart(ASSETS / "fuel_snapshot.png", "Recorded valuation entries by fuel field", [str(x[0]) for x in fuel], [x[1] for x in fuel], "Includes legacy/partial records; use only to illustrate the stored schema.")
    print(f"Created figures in {ASSETS}")


if __name__ == "__main__":
    main()
