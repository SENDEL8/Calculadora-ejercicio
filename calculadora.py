import tkinter as tk
from operaciones import ejecutar


BG = "#1e1e1e"
DBG = "#2d2d2d"
VERDE = "#66bb6a"
NARANJA = "#ffa726"
ROJO = "#ef5350"
GRIS = "#bdbdbd"
BLANCO = "#ffffff"


class Calculadora:
    def __init__(self, root):
        self.root = root
        root.title("Calculadora")
        root.configure(bg=BG)
        root.resizable(False, False)

        self.memoria = 0.0
        self.num1 = None
        self.op = None
        self.nuevo = True

        self._ui()

    def _ui(self):
        disp = tk.Frame(self.root, bg=BG)
        disp.pack(fill="x", padx=10, pady=(14, 4))

        self.pantalla = tk.Entry(
            disp, font=("Segoe UI", 22), justify="right",
            bg=DBG, fg=BLANCO, bd=0, insertbackground=BLANCO,
            relief=tk.FLAT
        )
        self.pantalla.pack(fill="x", ipady=6)
        self.pantalla.insert(0, "0")

        f = tk.Frame(self.root, bg=BG)
        f.pack(padx=8, pady=4)

        filas = [
            [("MC", "mem"), ("MR", "mem"), ("M+", "mem"), ("M-", "mem")],
            [("x²", "un"), ("x³", "un"), ("√", "un"), ("%", "bin")],
            [("⌫", "lim"), ("CE", "lim"), ("C", "lim"), ("±", "un")],
            [("7", "num"), ("8", "num"), ("9", "num"), ("÷", "bin")],
            [("4", "num"), ("5", "num"), ("6", "num"), ("×", "bin")],
            [("1", "num"), ("2", "num"), ("3", "num"), ("-", "bin")],
        ]
        colores = {"num": BLANCO, "bin": NARANJA, "un": NARANJA, "mem": GRIS, "lim": ROJO}

        for r, fila in enumerate(filas):
            for c, (txt, tp) in enumerate(fila):
                cmd = self._cmd(txt, tp)
                bg_color = colores[tp]
                fg = "#333" if bg_color != ROJO else BLANCO
                btn = tk.Button(
                    f, text=txt, font=("Segoe UI", 12), width=4, height=1,
                    bg=bg_color, fg=fg, bd=1, relief=tk.RAISED, cursor="hand2",
                    command=cmd
                )
                btn.grid(row=r, column=c, padx=2, pady=2, sticky="nsew")

        # fila del 0 . +
        btn0 = tk.Button(f, text="0", font=("Segoe UI", 12), bg=BLANCO, fg="#333",
                         bd=1, relief=tk.RAISED, cursor="hand2",
                         command=lambda: self._num("0"), width=9, height=1)
        btn0.grid(row=6, column=0, columnspan=2, padx=2, pady=2, sticky="nsew")
        for i, t in enumerate([".", "+"]):
            tp = "num" if t == "." else "bin"
            bgc = BLANCO if t == "." else NARANJA
            cmd = lambda v=t: self._punto() if v == "." else self._op(v)
            tk.Button(f, text=t, font=("Segoe UI", 12), bg=bgc, fg="#333",
                      bd=1, relief=tk.RAISED, cursor="hand2", width=4, height=1,
                      command=cmd).grid(row=6, column=i+2, padx=2, pady=2, sticky="nsew")

        # =
        tk.Button(f, text="=", font=("Segoe UI", 14), bg=VERDE, fg=BLANCO,
                  bd=1, relief=tk.RAISED, cursor="hand2", height=1,
                  command=self._igual, width=17).grid(
            row=7, column=0, columnspan=4, padx=2, pady=2, sticky="nsew")

    def _cmd(self, txt, tp):
        if tp == "num":
            return lambda v=txt: self._num(v)
        if tp == "bin":
            return lambda v=txt: self._op(v)
        if tp == "un":
            return lambda v=txt: self._unaria(v)
        if tp == "mem":
            return lambda v=txt: self._mem(v)
        if tp == "lim":
            if txt == "⌫":
                return self._borrar
            if txt == "CE":
                return self._ce
            return self._c

    def _valor(self):
        return float(self.pantalla.get())

    def _fmt(self, v):
        return str(int(v)) if v == int(v) else f"{v:g}"

    def _mostrar(self, v):
        self.pantalla.delete(0, tk.END)
        self.pantalla.insert(0, self._fmt(v))

    def _num(self, d):
        if self.nuevo:
            self.pantalla.delete(0, tk.END)
            self.nuevo = False
        act = self.pantalla.get()
        if act == "0" and d != ".":
            self.pantalla.delete(0, tk.END)
            self.pantalla.insert(0, d)
        else:
            self.pantalla.insert(tk.END, d)

    def _punto(self):
        if self.nuevo:
            self.pantalla.delete(0, tk.END)
            self.pantalla.insert(0, "0.")
            self.nuevo = False
            return
        if "." not in self.pantalla.get():
            self.pantalla.insert(tk.END, ".")

    def _op(self, s):
        if self.op and not self.nuevo:
            self._calc()
        self.num1 = self._valor()
        self.op = s
        self.nuevo = True

    def _unaria(self, s):
        try:
            v = self._valor()
            r = ejecutar(s, v)
            self._mostrar(r)
            self.num1 = r
            self.op = None
            self.nuevo = True
        except (ValueError, ZeroDivisionError) as e:
            self._mostrar(f"Error: {e}")
            self.nuevo = True
            self.op = None

    def _calc(self):
        if self.op is None:
            return
        try:
            r = ejecutar(self.op, self.num1, self._valor())
            self._mostrar(r)
            self.num1 = r
            self.op = None
            self.nuevo = True
        except (ValueError, ZeroDivisionError) as e:
            self._mostrar(f"Error: {e}")
            self.nuevo = True
            self.op = None

    def _igual(self):
        self._calc()

    def _borrar(self):
        act = self.pantalla.get()
        if len(act) <= 1 or (len(act) == 2 and act[0] == "-"):
            self.pantalla.delete(0, tk.END)
            self.pantalla.insert(0, "0")
        else:
            self.pantalla.delete(len(act)-1, tk.END)

    def _ce(self):
        self.pantalla.delete(0, tk.END)
        self.pantalla.insert(0, "0")
        self.nuevo = True

    def _c(self):
        self._ce()
        self.num1 = None
        self.op = None

    def _mem(self, s):
        try:
            v = self._valor()
        except ValueError:
            return
        if s == "MC":
            self.memoria = 0.0
        elif s == "MR":
            self._mostrar(self.memoria)
            self.nuevo = True
        elif s == "M+":
            self.memoria += v
        elif s == "M-":
            self.memoria -= v


if __name__ == "__main__":
    root = tk.Tk()
    Calculadora(root)
    root.mainloop()
