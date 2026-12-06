"""Create a technical concept drawing; requires matplotlib and the CAD generator."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyBboxPatch, Rectangle
from generate_universal import LT, LS, WIDTH, HEIGHT, LEFT, TOP, HOLE, THICKNESS

root = Path(__file__).parent
fig, (ax, section) = plt.subplots(1, 2, figsize=(12, 7),
                                gridspec_kw={'width_ratios': [1.45, 1]})
fig.suptitle('LS / LT universal plate — PHOTO-BASED CONCEPT', fontsize=16, weight='bold')
ax.add_patch(FancyBboxPatch((LEFT, TOP), WIDTH, HEIGHT,
                           boxstyle='round,pad=0,rounding_size=0.25',
                           facecolor='#f1f3f5', edgecolor='#454b52', linewidth=1.5))
for name, pts, color in [('LT', LT, '#ce6a16'), ('LS', LS, '#2563a6')]:
    for i, (x, y) in enumerate(pts, 1):
        ax.add_patch(Circle((x, y), HOLE/2, facecolor='white', edgecolor=color, linewidth=2))
        ax.plot(x, y, '+', color=color, markersize=5)
        ax.text(x+.26, y-.19, f'{name}{i}', color=color, fontsize=9)
    ax.plot([pts[0][0], pts[1][0], pts[3][0], pts[2][0], pts[0][0]],
            [pts[0][1], pts[1][1], pts[3][1], pts[2][1], pts[0][1]],
            '--', color=color, alpha=.45, linewidth=1)
ax.set(xlim=(-.85, 6.25), ylim=(5.05, -.9), xlabel='X — inches to right', ylabel='Y — inches down')
ax.set_aspect('equal')
ax.grid(alpha=.18)
ax.set_title('Face view: LT upper-left hole is (0, 0)', fontsize=11)
ax.text(2.5, 2.12, '8 × Ø0.4375 THRU\n6.250 × 5.125 × 0.375\nOutside corners R0.250',
        ha='center', va='center', fontsize=11, linespacing=1.5)

section.set_title('Section concept — not engine geometry', fontsize=11)
for y, label, spacer in [(3.1, 'LS configuration', False), (1.1, 'LT configuration', True)]:
    section.add_patch(Rectangle((0, y), THICKNESS, .8, facecolor='#9da4ad', edgecolor='black'))
    if spacer:
        section.add_patch(Rectangle((-.25, y), .25, .8, facecolor='#e0a14c', edgecolor='black'))
        section.text(-.125, y-.17, '0.250\nASSUMED', ha='center', va='top', fontsize=9, color='#a15411')
    section.text(.65, y+.4, label, va='center', fontsize=11)
    section.text(.1875, y+.95, '0.375 plate', ha='center', fontsize=9)
section.plot([.375, .375], [.6, 4.4], '--', color='#3c6c44', linewidth=1)
section.text(.4, .48, 'Outboard face aligned only\nunder reference assumption', fontsize=9, color='#3c6c44')
section.set(xlim=(-.65, 2.8), ylim=(0, 4.6))
section.axis('off')
fig.text(.5, .065, 'LS pattern: 4.4375 × 3.0625. LT selected: 4.750 × 3.625. LS origin offset: (+0.750, +1.000).',
         ha='center', fontsize=10)
fig.text(.5, .022, 'Photo inference cannot establish machining accuracy or same installed engine position. See UNIVERSAL_PLATE.md.',
         ha='center', fontsize=10, color='#a22b25')
fig.tight_layout(rect=(0, .16, 1, .94))
fig.savefig(root/'universal_plate_concept.pdf')
fig.savefig(root/'universal_plate_concept.png', dpi=160)
print('Created universal_plate_concept.pdf and .png')
