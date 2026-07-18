"""
Gera todas as texturas do HealthLineHUD pack.
Cores: gradiente verde→amarelo→vermelho, fundo transparente, borda preta.
"""
from PIL import Image, ImageDraw
import os

OUT = "/home/user/Bedrock-Server/HealthLineHUD/textures"

# ========== 1. HP BAR BACKGROUND (barra vazia/escura) ==========
def make_hp_bar_bg(size=128):
    """Fundo da barra de HP — borda preta + fundo cinza escuro transparente"""
    img = Image.new("RGBA", (size, size//4), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    # Fundo (borda preta 2px externa + cinza escuro interno)
    h = size // 4
    # Borda preta externa
    draw.rectangle([0, 0, size-1, h-1], outline=(0, 0, 0, 255), width=2)
    # Fundo interno cinza escuro
    draw.rectangle([2, 2, size-3, h-3], fill=(40, 40, 40, 220))
    img.save(f"{OUT}/entity/hp_bar_bg.png")
    print("✓ hp_bar_bg.png")

# ========== 2. HP BAR FILL (gradiente verde→amarelo→vermelho) ==========
def make_hp_bar_fill(size=128):
    """Gradiente horizontal: verde (esq) → amarelo (meio) → vermelho (dir)
    Cada pixel representa 1% de HP. O Molang vai usar UV offset pra mostrar
    só a parte proporcional.
    """
    h = size // 4
    img = Image.new("RGBA", (size, h), (0, 0, 0, 0))
    pixels = img.load()
    for x in range(size):
        # 0% = vermelho, 50% = amarelo, 100% = verde
        pct = x / (size - 1)
        if pct < 0.5:
            # vermelho (255,0,0) → amarelo (255,255,0)
            t = pct / 0.5
            r = 255
            g = int(255 * t)
            b = 0
        else:
            # amarelo (255,255,0) → verde (0,255,0)
            t = (pct - 0.5) / 0.5
            r = int(255 * (1 - t))
            g = 255
            b = 0
        # Brilho nas pontas superiores (efeito 3D leve)
        for y in range(h):
            # Mais brilhante no topo
            shade = 1.0 - (y / h) * 0.25
            pixels[x, y] = (int(r*shade), int(g*shade), int(b*shade), 255)
    img.save(f"{OUT}/entity/hp_bar_fill.png")
    print("✓ hp_bar_fill.png")

# ========== 3. HP BAR OVERLAY (highlight no topo pra dar efeito glossy) ==========
def make_hp_bar_overlay(size=128):
    """Brilho branco translúcido no topo (efeito gloss)"""
    h = size // 4
    img = Image.new("RGBA", (size, h), (0, 0, 0, 0))
    pixels = img.load()
    for x in range(size):
        for y in range(h):
            if y < h // 2:
                alpha = int(120 * (1 - y / (h // 2)))
                pixels[x, y] = (255, 255, 255, alpha)
            else:
                pixels[x, y] = (0, 0, 0, 0)
    img.save(f"{OUT}/entity/hp_bar_overlay.png")
    print("✓ hp_bar_overlay.png")

# ========== 4. HP NUMBER ATLAS (números 0-9 + %) ==========
def make_number_atlas():
    """Atlas com números 0-9, % e coração.
    Layout: 11 colunas x 1 linha, cada célula 32x32.
    Ordem: 0 1 2 3 4 5 6 7 8 9 %
    """
    cell = 32
    count = 11  # 0-9 + %
    img = Image.new("RGBA", (cell * count, cell), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    for i in range(count):
        char = str(i) if i < 10 else "%"
        x_center = i * cell + cell // 2
        y_center = cell // 2
        # Sombra preta
        draw.text((x_center - 7, y_center - 12), char, fill=(0, 0, 0, 200))
        # Número branco
        draw.text((x_center - 8, y_center - 13), char, fill=(255, 255, 255, 255))
    img.save(f"{OUT}/entity/hp_numbers.png")
    print("✓ hp_numbers.png")

# ========== 5. CORAÇÃO (ícone de HP) ==========
def make_heart_icon():
    img = Image.new("RGBA", (32, 32), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    # Coração pixel-art
    px = [
        "001110011100",
        "011111111111",
        "111111111111",
        "111111111111",
        "011111111110",
        "001111111100",
        "000111111000",
        "000011110000",
        "000001100000",
    ]
    # Centralizar
    off_x, off_y = 4, 6
    size_px = 2
    for r, line in enumerate(px):
        for c, ch in enumerate(line):
            if ch == "1":
                x1 = off_x + c * size_px
                y1 = off_y + r * size_px
                draw.rectangle([x1, y1, x1+size_px, y1+size_px], fill=(220, 30, 30, 255))
                # Brilho
                draw.rectangle([x1, y1, x1+size_px//2, y1+size_px//2], fill=(255, 100, 100, 255))
    img.save(f"{OUT}/entity/hp_heart.png")
    print("✓ hp_heart.png")

# ========== 6. PACK ICON (256x256) ==========
def make_pack_icon():
    img = Image.new("RGBA", (256, 256), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    # Fundo gradiente
    for y in range(256):
        t = y / 255
        r = int(20 + (40-20)*t)
        g = int(80 + (20-80)*t)
        b = int(40 + (40-40)*t)
        draw.line([(0, y), (256, y)], fill=(r, g, b, 255))
    # Barra HP grande
    bar_x, bar_y = 32, 110
    bar_w, bar_h = 192, 36
    draw.rectangle([bar_x-3, bar_y-3, bar_x+bar_w+2, bar_y+bar_h+2], fill=(0, 0, 0, 255), outline=(255, 255, 255, 200), width=2)
    # Gradiente dentro
    for x in range(bar_w):
        t = x / (bar_w - 1)
        if t < 0.5:
            r = 255
            g = int(255 * (t/0.5))
            b = 0
        else:
            r = int(255 * (1 - (t-0.5)/0.5))
            g = 255
            b = 0
        draw.line([(bar_x+x, bar_y), (bar_x+x, bar_y+bar_h-1)], fill=(r, g, b, 255))
    # Texto "HP"
    draw.text((50, 50), "Health", fill=(255, 255, 255, 255))
    draw.text((50, 75), "Line", fill=(180, 255, 180, 255))
    img.save("/home/user/Bedrock-Server/HealthLineHUD/pack_icon.png")
    print("✓ pack_icon.png")

# ========== 7. PARTICLE (sparkle/spark) ==========
def make_spark_particle():
    img = Image.new("RGBA", (16, 16), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    # Estrela 4-pontas com brilho
    cx, cy = 8, 8
    for angle, length in [(0, 7), (45, 5), (90, 7), (135, 5)]:
        import math
        rad = math.radians(angle)
        x = int(cx + math.cos(rad) * length)
        y = int(cy + math.sin(rad) * length)
        draw.line([(cx, cy), (x, y)], fill=(255, 255, 255, 230), width=2)
    # Centro brilhante
    draw.ellipse([5, 5, 11, 11], fill=(255, 255, 255, 255))
    draw.ellipse([6, 6, 10, 10], fill=(255, 240, 200, 255))
    img.save(f"{OUT}/particle/spark.png")
    print("✓ spark.png")

# ========== 8. PARTICLE (dano/impacto) ==========
def make_impact_particle():
    img = Image.new("RGBA", (16, 16), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    cx, cy = 8, 8
    # Gota de sangue estilizada
    draw.ellipse([4, 5, 12, 13], fill=(180, 0, 0, 255))
    draw.ellipse([5, 6, 11, 12], fill=(220, 30, 30, 255))
    draw.ellipse([6, 7, 9, 10], fill=(255, 100, 100, 200))
    img.save(f"{OUT}/particle/impact.png")
    print("✓ impact.png")

# ========== 9. PARTICLE (heal verde) ==========
def make_heal_particle():
    img = Image.new("RGBA", (16, 16), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    cx, cy = 8, 8
    # Cruz médica verde
    draw.rectangle([7, 3, 9, 13], fill=(50, 220, 50, 255))
    draw.rectangle([3, 7, 13, 9], fill=(50, 220, 50, 255))
    # Brilho
    draw.ellipse([5, 5, 11, 11], fill=(180, 255, 180, 200))
    img.save(f"{OUT}/particle/heal.png")
    print("✓ heal.png")

# ========== 10. BACKGROUND DA PLACA (placa 64x32) ==========
def make_plate_bg():
    """Placa preta semi-transparente atrás do nome/HP"""
    img = Image.new("RGBA", (128, 64), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    # Retângulo arredondado preto semi-transparente
    draw.rounded_rectangle([0, 0, 127, 63], radius=6, fill=(0, 0, 0, 140), outline=(255, 255, 255, 60), width=1)
    img.save(f"{OUT}/entity/plate_bg.png")
    print("✓ plate_bg.png")

# ========== RUN ALL ==========
os.makedirs(f"{OUT}/entity", exist_ok=True)
os.makedirs(f"{OUT}/particle", exist_ok=True)

make_hp_bar_bg()
make_hp_bar_fill()
make_hp_bar_overlay()
make_number_atlas()
make_heart_icon()
make_pack_icon()
make_spark_particle()
make_impact_particle()
make_heal_particle()
make_plate_bg()

print(f"\n✅ {len(os.listdir(f'{OUT}/entity'))} texturas de entity + {len(os.listdir(f'{OUT}/particle'))} partículas geradas")
