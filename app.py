from flask import Flask, render_template, request
import sympy as sp

app = Flask(__name__)


def find_root(f_text, approx_x, eps = 0.0001, max_iter=100):
    x = sp.Symbol("x")
    expr = sp.sympify(f_text)
    f = sp.lambdify(x, expr, "math")
    diff_f = sp.lambdify(x, sp.diff(expr), "math")

    for count in range(1, max_iter + 1):
        if diff_f(approx_x) == 0.0:
            print(f"нельзя делить на ноль, шаг {count}")
            return None
            break

        x = approx_x - f(approx_x) / diff_f(approx_x)
        if (abs(approx_x - x)) < eps:
            return x

        approx_x = x
    return x


@app.route('/', methods=['GET', 'POST'])
def index():
    result = ''
    expr_text = ''
    formula = ""
    x0=""

    if request.method == 'POST':
        try:
            formula = request.form.get('formula', '')
            expr_text = request.form['formula'].replace('^', '**')
            formula = expr_text
            expr = sp.sympify(expr_text)

            x0 = request.form.get('x0', '')
            x0 = request.form['x0']

            solutions = sp.solve(expr)
            solutions = ", ".join(str(sol).replace("I", "i") for sol in solutions)

            Newton = find_root(formula, float(x0))

            result = f"Решение уравнения {formula} = 0: {solutions}. По методу Ньютона при приближении x0 = {x0} корень равен {Newton:0.1f}."

        except Exception as e:
            result = f"Error: {e}"

    return render_template('index.html', formula=formula, x0=x0, result=result)


if __name__ == '__main__':
    app.run(debug=True)