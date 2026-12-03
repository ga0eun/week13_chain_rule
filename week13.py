
class Mul:
    """곱셈 노드 : 역방향에서 '상대편 입력'을 곱해 돌려보낸다"""

    def forward(self, a, b):
        self.a, self.b = a, b
        return a * b

    def backward(self, dout):
        return dout * self.b, dout * self.a      # (∂/∂a, ∂/∂b)


class Add:
    """덧셈 노드 : 역방향에서 기울기를 양쪽에 그대로 넘긴다"""

    def forward(self, a, b):
        return a + b

    def backward(self, dout):
        return dout, dout


def run(w, x, b, verbose=True):

    mul, add = Mul(), Add()

    # ---------- ① Forward ----------
    g = mul.forward(w, x)
    f = add.forward(g, b)

    # ---------- ② Backward ----------
    df = 1.0
    dg, db = add.backward(df)
    dw, dx = mul.backward(dg)

    if verbose:
        print("① Forward")
        print(f"    g = w * x = {w} * {x} = {g}")
        print(f"    f = g + b = {g} + {b} = {f}\n")

        print("② Backward")
        print(f"    ∂f/∂f = {df}                    (씨앗)")
        print(f"    ∂f/∂g = {dg}    ∂f/∂b = {db}    (+ 노드 : 그대로)")
        print(f"    ∂f/∂w = ∂f/∂g × x = {dg} × {x} = {dw}   (× 노드 : 상대값 x)")
        print(f"    ∂f/∂x = ∂f/∂g × w = {dg} × {w} = {dx}   (× 노드 : 상대값 w)")

    return f, {"w": dw, "x": dx, "b": db, "g": dg, "f": df}


def verify(w, x, b):
    """각 입력을 실제로 1만큼 올려서 f가 얼마나 움직이는지 확인"""

    base, grad = run(w, x, b, verbose=False)

    print("\n③ 검산 - 입력을 1 올리면 f가 얼마나 움직이나")
    print(f"{'입력':<6}{'원래 f':>8}{'바꾼 뒤 f':>11}{'변화':>8}{'기울기':>9}")

    for name, new in (
        ("w", (w + 1, x, b)),
        ("x", (w, x + 1, b)),
        ("b", (w, x, b + 1)),
    ):

        after = run(*new, verbose=False)[0]

        print(
            f"{name:<6}{base:>8}{after:>11}{after - base:>8}{grad[name]:>9}"
        )


if __name__ == "__main__":

    # 원본 : W=-2.0, X=5.0, B=3.0
    # 변경 : W=4.0, X=7.0, B=2.0
  
    W, X, B = 4.0, 7.0, 2.0

    run(W, X, B)
    verify(W, X, B)

    print("\n④ f 를 x 의 함수로 보면   f = w*x + b = 4x + 2")
    print(f"{'x':>4}{'f':>8}")

    for xi in range(3, 8):
        print(f"{xi:>4}{W * xi + B:>8}")

    print("\n→ x가 1 늘 때마다 f는 4씩 늘어난다 = 직선의 기울기 = ∂f/∂x = w")
