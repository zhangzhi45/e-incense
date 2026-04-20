from PIL import Image, ImageDraw, ImageFilter
from pathlib import Path

root = Path('/Volumes/D盘/张慕羊/AI项目/产品/电子香')
img_path = root / 'IMG_0909.JPG'
out_dir = root / 'layers'
out_dir.mkdir(exist_ok=True)

img = Image.open(img_path).convert('RGBA')
w, h = img.size

# 1) 背景层（上半部墙面纹理）
bg = img.crop((0, 0, w, int(h * 0.74))).convert('RGB')
bg.save(out_dir / 'bg-wall.jpg', quality=95)

# 2) 木桌层（下方桌面）
table = img.crop((0, int(h * 0.70), w, h)).convert('RGB')
table.save(out_dir / 'table.jpg', quality=95)

# 3) 香炉主体层（带柔边透明）
censer_box = (
    int(w * 0.23),
    int(h * 0.38),
    int(w * 0.77),
    int(h * 0.82),
)
censer = img.crop(censer_box).convert('RGBA')
mask = Image.new('L', censer.size, 0)
d = ImageDraw.Draw(mask)
d.rounded_rectangle((10, 10, censer.size[0]-10, censer.size[1]-10), radius=28, fill=255)
mask = mask.filter(ImageFilter.GaussianBlur(10))
censer.putalpha(mask)
censer.save(out_dir / 'censer.png')

# 4) 烟雾层（上部中心区域，透明柔边）
smoke_box = (
    int(w * 0.40),
    int(h * 0.02),
    int(w * 0.60),
    int(h * 0.40),
)
smoke = img.crop(smoke_box).convert('RGBA')
sm_mask = Image.new('L', smoke.size, 0)
sd = ImageDraw.Draw(sm_mask)
sd.ellipse((0, 0, smoke.size[0], smoke.size[1]), fill=255)
sm_mask = sm_mask.filter(ImageFilter.GaussianBlur(22))
smoke.putalpha(sm_mask)
smoke.save(out_dir / 'smoke.png')

# 5) 炉身纹样层（中间圆徽区域）
pattern_box = (
    int(w * 0.42),
    int(h * 0.58),
    int(w * 0.58),
    int(h * 0.70),
)
pattern = img.crop(pattern_box).convert('RGBA')
pt_mask = Image.new('L', pattern.size, 0)
pd = ImageDraw.Draw(pt_mask)
pd.ellipse((0, 0, pattern.size[0]-1, pattern.size[1]-1), fill=255)
pt_mask = pt_mask.filter(ImageFilter.GaussianBlur(2))
pattern.putalpha(pt_mask)
pattern.save(out_dir / 'pattern.png')

print('done', w, h)
