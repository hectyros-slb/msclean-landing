import svgwrite
import cairosvg
import os
OUTPUT_DIR = "output"
os.makedirs(OUTPUT_DIR, exist_ok=True)
def save_svg(dwg, name):
    dwg.saveas(os.path.join(OUTPUT_DIR, name))
def svg_to_png(svg, png, w, h):
    cairosvg.svg2png(url=os.path.join(OUTPUT_DIR, svg),
                     write_to=os.path.join(OUTPUT_DIR, png),
                     output_width=w, output_height=h)
# Horizontal variant
dwg = svgwrite.Drawing(size=("2000px", "500px"))
dwg.add(dwg.rect(insert=(0,0), size=("2000","500"), fill="#ffffff"))
leaf = dwg.path(d="M 400 250 C 400 150 600 100 800 150 C 1000 200 1200 300 1200 400 C 1200 500 1000 450 800 400 C 600 350 400 350 400 250 Z",
                fill="#27AE60", stroke="#196F3D", stroke_width=4)
dwg.add(leaf)
droplet = dwg.path(d="M 1400 200 C 1400 150 1500 100 1600 150 C 1700 200 1700 300 1600 350 C 1500 400 1400 350 1400 200 Z",
                   fill="#3498DB", stroke="#1B4F72", stroke_width=3)
dwg.add(droplet)
dwg.add(dwg.text("MS CLEAN", insert=(1000,250), text_anchor="middle", fill="#2C3E50",
                 font_size="90", font_family="Arial", font_weight="bold"))
dwg.add(dwg.text("30+ Anos de Experiência", insert=(1000,340), text_anchor="middle", fill="#7F8C8D",
                 font_size="40", font_family="Arial"))
save_svg(dwg, "logo2_horizontal.svg")
svg_to_png("logo2_horizontal.svg", "logo2_horizontal.png", 2000, 500)
print("Logo 2 horizontal created")
# Vertical variant
dwg = svgwrite.Drawing(size=("500px", "2000px"))
dwg.add(dwg.rect(insert=(0,0), size=("500","2000"), fill="#ffffff"))
leaf = dwg.path(d="M 250 500 C 250 400 350 300 450 400 C 550 500 550 700 450 800 C 350 900 250 800 250 700 Z",
                fill="#27AE60", stroke="#196F3D", stroke_width=4)
dwg.add(leaf)
droplet = dwg.path(d="M 250 1200 C 250 1150 300 1100 350 1150 C 400 1200 400 1300 350 1350 C 300 1400 250 1350 250 1200 Z",
                   fill="#3498DB", stroke="#1B4F72", stroke_width=3)
dwg.add(droplet)
dwg.add(dwg.text("MS CLEAN", insert=(250,1600), text_anchor="middle", fill="#2C3E50",
                 font_size="80", font_family="Arial", font_weight="bold", writing_mode="tb"))
dwg.add(dwg.text("Limpezas Profissionais", insert=(250,1700), text_anchor="middle", fill="#7F8C8D",
                 font_size="40", font_family="Arial", writing_mode="tb"))
save_svg(dwg, "logo2_vertical.svg")
svg_to_png("logo2_vertical.svg", "logo2_vertical.png", 500, 2000)
print("Logo 2 vertical created")
# Icon variant
dwg = svgwrite.Drawing(size=("1024px", "1024px"))
dwg.add(dwg.rect(insert=(0,0), size=("1024","1024"), fill="#ffffff"))
leaf = dwg.path(d="M 512 256 C 512 156 712 106 912 156 C 1112 206 1312 306 1312 406 C 1312 506 1112 456 912 406 C 712 356 512 356 512 256 Z",
                fill="#27AE60", stroke="#196F3D", stroke_width=8)
dwg.add(leaf)
droplet = dwg.path(d="M 512 700 C 512 650 612 600 712 650 C 812 700 812 800 712 850 C 612 900 512 850 512 700 Z",
                   fill="#3498DB", stroke="#1B4F72", stroke_width=6)
dwg.add(droplet)
dwg.add(dwg.text("MS", insert=(512,600), text_anchor="middle", fill="#2C3E50",
                 font_size="120", font_family="Arial", font_weight="bold"))
dwg.add(dwg.text("CLEAN", insert=(512,700), text_anchor="middle", fill="#2C3E50",
                 font_size="80", font_family="Arial"))
save_svg(dwg, "logo2_icon.svg")
svg_to_png("logo2_icon.svg", "logo2_icon.png", 1024, 1024)
print("Logo 2 icon created")
