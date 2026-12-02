# Personnalise le projet Android généré par Capacitor : icône, plein écran, écran toujours allumé.
import glob, json, os
from PIL import Image, ImageDraw

# --- icône Phantom Velocity (dégradé sombre + V rose/cyan)
S = 512
im = Image.new('RGB', (S, S))
d = ImageDraw.Draw(im)
for y in range(S):
    t = y / S
    d.line([(0, y), (S, y)], fill=(int(34 - 26 * t), int(10 - 6 * t), int(66 - 46 * t)))
for i, w in enumerate((10, 6, 4)):
    y = 170 + i * 70
    d.line([(40, y), (150 - i * 20, y)], fill=(56, 225, 255), width=w)
d.polygon([(110, 110), (206, 110), (256, 330), (306, 110), (402, 110), (302, 430), (210, 430)], fill=(255, 61, 127))
d.line([(402, 110), (302, 430)], fill=(56, 225, 255), width=14)
res = 'android/app/src/main/res'
for k, px in {'mdpi': 48, 'hdpi': 72, 'xhdpi': 96, 'xxhdpi': 144, 'xxxhdpi': 192}.items():
    ic = im.resize((px, px), Image.LANCZOS)
    for n in ('ic_launcher', 'ic_launcher_round', 'ic_launcher_foreground'):
        ic.save(f'{res}/mipmap-{k}/{n}.png')
os.system(f'rm -rf {res}/mipmap-anydpi-v26')

# --- plein écran (barre d'état masquée)
p = f'{res}/values/styles.xml'
s = open(p).read()
tag = '<style name="AppTheme.NoActionBar" parent="Theme.AppCompat.DayNight.NoActionBar">'
s = s.replace(tag, tag + '\n        <item name="android:windowFullscreen">true</item>')
open(p, 'w').write(s)

# --- écran toujours allumé pendant le jeu
for f in glob.glob('android/app/src/main/java/**/MainActivity.java', recursive=True):
    pkg = open(f).read().split('package ')[1].split(';')[0]
    open(f, 'w').write(
        f'package {pkg};\nimport android.os.Bundle;\nimport android.view.WindowManager;\nimport com.getcapacitor.BridgeActivity;\n'
        'public class MainActivity extends BridgeActivity {\n'
        '  @Override public void onCreate(Bundle b) { super.onCreate(b); getWindow().addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON); }\n}\n')

# --- fond sombre
cfg = json.load(open('capacitor.config.json'))
cfg['backgroundColor'] = '#05040a'
json.dump(cfg, open('capacitor.config.json', 'w'), indent=2)
print('Personnalisation terminée')
