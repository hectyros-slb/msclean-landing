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
circle = dwg.circle(center=(500,250), r=200, fill="#34495E", stroke="#1C2833", stroke_width=8)
dwg.add(circle)
inner = dwg.circle(center=(500,250), r=150, fill="#5D6D7E", stroke="#1C2833", stroke_width=4)
dwg.add(inner)
brush = dwg.path(d="M 380 200 L 420 200 L 420 280 L 380 280 Z", fill="#F1C40F")
dwg.add(brush)
bucket = dwg.path(d="M 520 200 L 620 200 L 600 300 L 540 300 Z", fill="#E74C3C")
dwg.add(bucket)
dwg.add(dwg.text("MS CLEAN", insert=(1200,200), text_anchor="middle", fill="#2C3E50",
                 font_size="100", font_family="Arial", font_weight="bold"))
dwg.add(dwg.text("Desde 1994", insert=(1200,280), text_anchor="middle", fill="#7F8C8D",
                 font_size="50", font_family="Arial"))
dwg.add(dwg.text("Limpezas de Escritórios & Condomínios", insert=(1200,350), text_anchor="middle", fill="#95A5A6",
                 font_size="40", font_family="Arial"))
save_svg(dwg, "logo3_horizontal.svg")
svg_to_png("logo3_horizontal.svg", "logo3_horizontal.png", 2000, 500)
print("Logo 3 horizontal created")
# Vertical variant
dwg = svgwrite.Drawing(size=("500px", "2000px"))
dwg.add(dwg.rect(insert=(0,0), size=("500","2000"), fill="#ffffff"))
circle = dwg.circle(center=(250,500), r=200, fill="#34495E", stroke="#1C2833", stroke_width=8)
dwg.add(circle)
inner = dwg.circle(center=(250,500), r=150, fill="#5D6D7E", stroke="#1C2833", stroke_width=4)
dwg.add(inner)
brush = dwg.path(d="M 150 420 L 190 420 L 190 500 L 150 500 Z", fill="#F1C40F")
dwg.add(brush)
bucket = dwg.path(d="M 280 420 L 380 420 L 360 520 L 300 520 Z", fill="#E74C3C")
dwg.add(bucket)
dwg.add(dwg.text("MS CLEAN", insert=(250,1200), text_anchor="middle", fill="#2C3E50",
                 font_size="80", font_family="Arial", font_weight="bold", writing_mode="tb"))
dwg.add(dwg.text("Limpezas Profissionais", insert=(250,1300), text_anchor="middle", fill="#7F8C8D",
                 font_size="40", font_family="Arial", writing_mode="tb"))
dwg.add(dwg.text("30+ Anos", insert=(250,1400), text_anchor="middle", fill="#95A5A6",
                 font_size="35", font_family="Arial", writing_mode="tb"))
save_svg(dwg, "logo3_vertical.svg")
svg_to_png("logo3_vertical.svg", "logo3_vertical.png", 500, 2000)
print("Logo 3 vertical created")
# Icon variant
dwg = svgwrite.Drawing(size=("1024px", "1024px"))
dwg.add(dwg.rect(insert=(0,0), size=("1024","1024"), fill="#ffffff"))
circle = dwg.circle(center=(512,512), r=400, fill="#34495E", stroke="#1C2833", stroke_width=16)
dwg.add(circle)
inner = dwg.circle(center=(512,512), r=300, fill="#5D6D7E", stroke="#1C2833", stroke_width=8)
dwg.add(inner)
brush = dwg.path(d="M 412 412 L 452 412 L 452 512 L 412 512 Z", fill="#F1C40F")
dwg.add(brush)
bucket = dwg.path(d="M 552 412 L 652 412 L 632 512 L 572 512 Z", fill="#E74C3C")
dwg.add(bucket)
dwg.add(dwg.text("MS", insert=(512,700), text_anchor="middle", fill="#ECF0F1",
                 font_size="120", font_family="Arial", font_weight="bold"))
dwg.add(dwg.text("CLEAN", insert=(512,800), text_anchor="middle", fill="#BDC3C7",
                 font_size="80", font_family="Arial"))
save_svg(dwg, "logo3_icon.svg")
svg_to_png("logo3_icon.svg", "logo3_icon.png", 1024, 1024)
print("Logo 3 icon created")
