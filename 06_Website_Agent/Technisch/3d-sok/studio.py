import sys, cv2, numpy as np
src, dst = sys.argv[1], sys.argv[2]
L = cv2.cvtColor(cv2.imread(src), cv2.COLOR_BGR2GRAY).astype(np.float32)
den = cv2.bilateralFilter(L, 9, 28, 7)
den = cv2.bilateralFilter(den, 9, 22, 5)
# printmasker: alleen rond een echt zwarte kern (echte print/silicone); donkere scanschaduw
# zonder kern wordt stof. Binnen dat gebied een vloeiende overgang i.p.v. een harde grens,
# zodat letters en logo strak maar niet gekarteld worden.
core = (den < 58).astype(np.uint8)
n, lab, st, _ = cv2.connectedComponentsWithStats(core, 8)
core[np.isin(lab, np.where(st[:, cv2.CC_STAT_AREA] < 40)[0])] = 0
near = cv2.GaussianBlur(cv2.dilate(core, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (15, 15))).astype(np.float32), (0, 0), 3)
sharp = cv2.GaussianBlur(den, (0, 0), 0.8)
w = np.clip((128 - sharp) / (128 - 70), 0, 1)
w = w * w * (3 - 2 * w)                        # contrast in de overgang
w = w * np.clip(near * 1.4, 0, 1)
# glansvlekjes binnen print: kleine lichte eilandjes volledig zwart
hard = (den < 92).astype(np.uint8) & (near > .5).astype(np.uint8)
n, lab, st, _ = cv2.connectedComponentsWithStats(1 - hard, 8)
w[np.isin(lab, np.where(st[:, cv2.CC_STAT_AREA] < 900)[0])] = 1
m = 1 - w
# stof: egaal wit + subtiele breistructuur uit het origineel
knit = L - cv2.GaussianBlur(L, (0, 0), 3.0)
base = cv2.GaussianBlur(den, (0, 0), 18)
fabric = 231 + np.clip(knit, -20, 20) * 0.55 + (base - 165) * 0.08
fabric = np.clip(fabric, 205, 243)
ink = np.full_like(L, 22.0)
out = ink * (1 - m) + fabric * m
cv2.imwrite(dst, np.clip(out, 0, 255).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 95])
