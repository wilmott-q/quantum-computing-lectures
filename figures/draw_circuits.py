"""Redraws the diagrams that were TikZ pictures in the LaTeX notes."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, Ellipse, Arc

OUT = Path(__file__).resolve().parent
plt.rcParams.update({"mathtext.fontset": "cm", "font.size": 15})

class Circuit:
    def __init__(self, wires, length, w=8, gap=1.0, pad=1.3, top=.6, bottom=.6):
        self.y = [-gap * i for i in range(wires)]
        h = gap * (wires - 1) + top + bottom
        self.fig, self.ax = plt.subplots(figsize=(w, w * h / (length + 2 * pad)))
        self.ax.set(xlim=(-pad, length + pad), ylim=(self.y[-1] - bottom, top), aspect="equal")
        self.ax.axis("off")
        self.fig.subplots_adjust(0, 0, 1, 1)
        self.wires = [[0, length] for _ in range(wires)]
    def wire(self, i, a, b): self.wires[i] = [a, b]
    def label(self, i, left="", right=""):
        a, b = self.wires[i]
        self.ax.text(a - .12, self.y[i], left, ha="right", va="center")
        self.ax.text(b + .12, self.y[i], right, ha="left", va="center")
    def gate(self, x, i, name, w=.6, h=.6):
        self.ax.add_patch(Rectangle((x - w/2, self.y[i] - h/2), w, h, fc="white", ec="black", lw=1.3, zorder=3))
        self.ax.text(x, self.y[i], name, ha="center", va="center", zorder=4)
    def box(self, x, i, j, name, w=1.1):
        t, b = self.y[i] + .4, self.y[j] - .4
        self.ax.add_patch(Rectangle((x - w/2, b), w, t - b, fc="white", ec="black", lw=1.3, zorder=3))
        self.ax.text(x, (t + b)/2, name, ha="center", va="center", zorder=4)
    def meter(self, x, i):
        self.gate(x, i, "")
        self.ax.add_patch(Arc((x, self.y[i] - .12), .4, .4, theta1=0, theta2=180, lw=1.3, zorder=4))
        self.ax.plot([x, x + .17], [self.y[i] - .12, self.y[i] + .19], "k", lw=1.3, zorder=4)
    def cnot(self, x, controls, target):
        r, ys = .16, [self.y[c] for c in controls]
        yt = self.y[target]
        for c in ys: self.ax.add_patch(Circle((x, c), .07, fc="black", zorder=4))
        lo, hi = min(ys + [yt - r]), max(ys + [yt + r])
        self.ax.plot([x, x], [lo, hi], "k", lw=1.3, zorder=3)
        self.ax.add_patch(Circle((x, yt), r, fc="none", ec="black", lw=1.3, zorder=3))
    def text(self, x, y, s, **k): self.ax.text(x, y, s, ha=k.pop("ha", "center"), va="center", **k)
    def save(self, name):
        for i, (a, b) in enumerate(self.wires): self.ax.plot([a, b], [self.y[i]] * 2, "k", lw=1.3, zorder=1)
        self.fig.savefig(OUT / f"{name}.png", dpi=170); plt.close(self.fig)

def ket(s): return rf"$|{s}\rangle$"

c = Circuit(5, 6, w=8, gap=.8, pad=1.6, top=.95, bottom=1.25)
for i, n in enumerate(["1", "2", "3", "4", "n"]):
    c.label(i, ket(rf"\psi_{n}")); c.meter(5.2, i)
c.box(2.7, 0, 4, "$U$", w=1.8)
c.text(2.7, -3.85, "quantum circuit", fontsize=12)
c.text(.7, -3.85, "input", fontsize=12); c.text(5.2, -3.85, "measured\nstate (answer)", fontsize=12)
c.text(4.25, -3.85, "output", fontsize=12)
c.ax.annotate("", (5.4, .7), (.3, .7), arrowprops=dict(arrowstyle="->")); c.text(2.7, .85, "time", fontsize=12)
c.text(-.45, -2.8, r"$\vdots$")
c.save("circuit-schematic")

c = Circuit(1, 2, w=4, top=.5, bottom=.5); c.gate(1, 0, "$U$"); c.save("one-qubit-gate")

c = Circuit(2, 2.6, w=6, pad=1.9, top=.7, bottom=.7); c.cnot(1.3, [0], 1)
c.label(0, ket("a"), ket("a")); c.label(1, ket("b"), ket(r"b\oplus a"))
c.text(1.3, .35, "control qubit", fontsize=12); c.text(1.3, -1.42, "target qubit", fontsize=12); c.save("cnot")

c = Circuit(2, 4, w=6, top=.5, bottom=.5); c.cnot(1, [0], 1); c.cnot(2, [1], 0); c.cnot(3, [0], 1)
c.label(0, ket(r"\psi_1"), ket(r"\psi_2")); c.label(1, ket(r"\psi_2"), ket(r"\psi_1")); c.save("swap")

c = Circuit(2, 7.4, w=9, pad=1.5, top=.8, bottom=.6)
c.label(0, "Alice " + ket("0")); c.label(1, "Bob " + ket("0"))
c.gate(.7, 0, "$H$"); c.cnot(1.6, [0], 1); c.text(2.25, -.5, ket(r"\Phi^+")); c.gate(3.1, 0, "$U$")
c.cnot(4.5, [0], 1); c.gate(5.4, 0, "$H$"); c.meter(6.6, 0); c.meter(6.6, 1)
c.ax.add_patch(Rectangle((4.15, -1.35), 1.65, 1.8, fc="none", ec="#1f5f99", ls="--")); c.text(4.95, .62, "$B$", color="#1f5f99")
c.save("dense-coding")

c = Circuit(2, 6, w=8, pad=1.4, top=.5, bottom=.5)
c.label(0, ket("0"), "output"); c.label(1, ket("1"))
c.gate(.8, 0, "$H$"); c.gate(.8, 1, "$H$"); c.box(2.4, 0, 1, "$U_f$"); c.gate(4, 0, "$H$"); c.meter(5.1, 0); c.save("deutsch")

c = Circuit(4, 9, w=10, pad=.7, top=.6, bottom=.6)
for i in range(4):
    c.gate(.5, i, "$H$"); c.gate(3, i, "$H$"); c.gate(3.9, i, "$X$"); c.gate(7.3, i, "$X$"); c.gate(8.2, i, "$H$")
c.box(1.75, 0, 3, "Oracle", w=1.3); c.gate(4.8, 3, "$H$"); c.cnot(5.6, [0, 1, 2], 3); c.gate(6.4, 3, "$H$")
c.text(-.35, -2.5, r"$\vdots$"); c.text(5.75, -2.5, "")
c.ax.add_patch(Rectangle((2.55, -3.45), 6.1, 3.9, fc="none", ec="#1f5f99", ls="--")); c.text(5.6, .5, "diffusion $D$", color="#1f5f99", fontsize=12, bbox=dict(fc="white", ec="none", pad=1))
c.save("grover-circuit")

fig, ax = plt.subplots(figsize=(6, 5.6)); ax.set(xlim=(-1.55, 1.7), ylim=(-1.35, 1.5), aspect="equal"); ax.axis("off")
ax.add_patch(Circle((0, 0), 1, fc="none", ec="black", lw=1.4))
t = np.linspace(0, np.pi, 100)
ax.plot(np.cos(t), .3 * np.sin(t), "k--", lw=1); ax.plot(np.cos(t), -.3 * np.sin(t), "k", lw=1.2)
P = lambda x, y, z: np.array([y - .42 * x, z - .27 * x])
for v, n, off in [((1.75, 0, 0), "$x$", (.06, -.12)), ((0, 1.4, 0), "$y$", (.08, 0)), ((0, 0, 1.35), "$z$", (0, .08))]:
    ax.annotate("", P(*v), (0, 0), arrowprops=dict(arrowstyle="-|>", color="black")); ax.text(*(P(*v) + off), n, ha="center", va="center")
for v, n, off in [((0, 0, 1), "0", (.14, .08)), ((0, 0, -1), "1", (0, -.14)), ((0, 1, 0), "+i", (.17, -.11)), ((0, -1, 0), "-i", (-.2, 0)), ((1, 0, 0), "+", (.02, -.15)), ((-1, 0, 0), "-", (.32, .07))]:
    ax.plot(*P(*v), "o", color="#1f5f99"); ax.text(*(P(*v) + off), ket(n), color="#1f5f99", ha="center", va="center")
th, ph = .85, 1.05
s = np.array([np.cos(ph) * np.sin(th), np.sin(ph) * np.sin(th), np.cos(th)]); f = s * [1, 1, 0]
ax.annotate("", P(*s), (0, 0), arrowprops=dict(arrowstyle="-|>", color="#c2571a", lw=2.2)); ax.text(*(P(*s) + [-.02, .1]), ket(r"\psi"), color="#c2571a")
for a, b in ((s, f), (np.zeros(3), f)): ax.plot(*np.array([P(*a), P(*b)]).T, "--", color="#c2571a")
u = np.linspace(0, th, 30); ax.plot(*np.array([P(.35*np.cos(ph)*np.sin(q), .35*np.sin(ph)*np.sin(q), .35*np.cos(q)) for q in u]).T, color="#c2571a")
u = np.linspace(0, ph, 30); ax.plot(*np.array([P(.45*np.cos(q), .45*np.sin(q), 0) for q in u]).T, color="#c2571a")
ax.text(.1, .42, r"$\theta$", color="#c2571a"); ax.text(.0, -.27, r"$\phi$", color="#c2571a")
fig.savefig(OUT / "bloch-derived.png", dpi=150, bbox_inches="tight"); plt.close(fig)
