import streamlit as st
import pandas as pd
import math

# ==========================================
# PAGE CONFIGURATION
# ==========================================
st.set_page_config(page_title="CNS Exam Solver", layout="wide")

# Custom CSS to make it look like a paper document
st.markdown("""
<style>
    .main {
        background-color: #f9f9f9;
    }
    h1 {
        color: #2c3e50;
        border-bottom: 2px solid #2c3e50;
        padding-bottom: 10px;
    }
    h2, h3 {
        color: #16a085;
    }
    .stAlert {
        border-left: 5px solid #16a085;
    }
</style>
""", unsafe_allow_html=True)

st.title("📝 CNS Assignment - Exam Quality Solver")
st.markdown("""
**Instructions:** Select the specific question from the **sidebar** (left panel). The output below is formatted to be copied directly for high marks. It includes:
* **The Objective** (What we are solving)
* **The Formulas** (Theorems used)
* **Step-by-Step Derivation** (Calculation trail)
* **Final Verification**
""")

# ==========================================
# MATH UTILITIES
# ==========================================

def get_gcd_extended(a, b):
    if a == 0:
        return b, 0, 1
    d, x1, y1 = get_gcd_extended(b % a, a)
    x = y1 - (b // a) * x1
    y = x1
    return d, x, y

def mod_inverse(a, m):
    a = a % m
    for x in range(1, m):
        if (a * x) % m == 1:
            return x
    return None

# ==========================================
# SOLVER LOGIC
# ==========================================

def solve_q1():
    st.header("Question 1: Euclidean Algorithm")
    st.write(" **Objective:** Find the Greatest Common Divisor (GCD) of the given pairs using the Euclidean Algorithm.")
    st.write("**Theorem:** $GCD(a, b) = GCD(b, r)$ where $r = a \pmod b$. The process repeats until the remainder is $0$. The last non-zero remainder is the GCD.")

    pairs = [("1.a", 88, 220), ("1.b", 300, 42)]

    for label, a, b in pairs:
        st.subheader(f"Part {label}: GCD({a}, {b})")
        
        # Ensure a is the larger number for standard presentation, though algorithm works either way
        if b > a:
            st.write(f"Note: Standard practice is to set $a > b$. Swapping inputs: $a={b}, b={a}$.")
            a, b = b, a
        
        st.markdown("**Step-by-Step Calculation Table:**")
        
        steps = []
        step_num = 1
        curr_a, curr_b = a, b
        
        while curr_b != 0:
            q = curr_a // curr_b
            r = curr_a % curr_b
            equation = f"{curr_a} = {q}({curr_b}) + {r}"
            steps.append([step_num, curr_a, curr_b, r, equation])
            curr_a, curr_b = curr_b, r
            step_num += 1
            
        df = pd.DataFrame(steps, columns=["Step", "a", "b", "Remainder (r)", "Equation (a = qb + r)"])
        st.table(df)
        
        gcd = curr_a
        st.success(f"**Conclusion:** Since the remainder reached 0, the process stops. The last non-zero remainder is **{gcd}**.")
        st.latex(f"\\therefore GCD({a}, {b}) = {gcd}")
        st.divider()

def solve_q2():
    st.header("Question 2: Extended Euclidean Algorithm")
    st.write("**Objective:** Find $GCD(a,b)$ and integers $s, t$ such that $s \cdot a + t \cdot b = GCD(a,b)$.")
    st.write("**Method:** We perform the Euclidean algorithm while simultaneously updating coefficients $s$ and $t$.")
    
    problems = [("2.a", 4, 7), ("2.b", 291, 42)]
    
    for label, a, b in problems:
        st.subheader(f"Part {label}: Inputs $a={a}, b={b}$")
        
        # Initialization explanation
        st.write("We initialize:")
        st.latex(r"\begin{aligned} r_1 &= a, & r_2 &= b \\ s_1 &= 1, & s_2 &= 0 \\ t_1 &= 0, & t_2 &= 1 \end{aligned}")
        
        r1, r2 = a, b
        s1, s2 = 1, 0
        t1, t2 = 0, 1
        
        data = []
        
        while r2 > 0:
            q = r1 // r2
            r = r1 - q * r2
            s_new = s1 - q * s2
            t_new = t1 - q * t2
            
            row = {
                "q": q,
                "r1": r1, "r2": r2, "r": r,
                "s1": s1, "s2": s2, "s (new)": s_new,
                "t1": t1, "t2": t2, "t (new)": t_new
            }
            data.append(row)
            
            r1, r2 = r2, r
            s1, s2 = s2, s_new
            t1, t2 = t2, t_new
            
        st.table(pd.DataFrame(data))
        
        st.success("**Final Result Extraction:**")
        st.write(f"The process stops when $r=0$. The values from the previous step are:")
        st.latex(f"GCD = {r1}")
        st.latex(f"s = {s1}, \\quad t = {t1}")
        
        st.info("**Verification (Check for Full Marks):**")
        st.write(f"Check if $s(a) + t(b) = GCD$:")
        st.latex(f"({s1})({a}) + ({t1})({b}) = {s1*a} + {t1*b} = {s1*a + t1*b}")
        st.write("The values match.")
        st.divider()

def solve_q3_q4(q_num):
    if q_num == 3:
        st.header("Question 3: Modular Addition")
        op_name = "Addition"
        symbol = "+"
        problems = [("3.a", 273, 147, 10), ("3.b", 4223, 17323, 10)]
    else:
        st.header("Question 4: Modular Multiplication")
        op_name = "Multiplication"
        symbol = "\\times"
        problems = [("4.a", 125, 45, 10), ("4.b", 424, 32, 10)]

    st.write(f"**Objective:** Perform {op_name} using the property of modular arithmetic (Reduction First).")
    st.latex(r"(A \text{ op } B) \pmod n = [(A \pmod n) \text{ op } (B \pmod n)] \pmod n")
    
    for label, a, b, m in problems:
        st.subheader(f"Part {label}: $({a} {symbol} {b}) \pmod {{ {m} }}$")
        
        st.markdown("**Step 1: Reduce operands individually**")
        a_red = a % m
        b_red = b % m
        st.write(f"Divide {a} by {m}: Remainder is **{a_red}**.")
        st.write(f"Divide {b} by {m}: Remainder is **{b_red}**.")
        st.latex(f"{a} \equiv {a_red} \pmod{{{m}}}")
        st.latex(f"{b} \equiv {b_red} \pmod{{{m}}}")
        
        st.markdown(f"**Step 2: Perform {op_name} on residues**")
        if q_num == 3:
            res = a_red + b_red
            st.latex(f"{a_red} + {b_red} = {res}")
        else:
            res = a_red * b_red
            st.latex(f"{a_red} \\times {b_red} = {res}")
            
        st.markdown("**Step 3: Final Modular Reduction**")
        final = res % m
        if res >= m:
            st.write(f"Since {res} $\ge$ {m}, we reduce again.")
            st.latex(f"{res} \pmod{{{m}}} = {final}")
        else:
            st.write(f"Since {res} < {m}, it is already in simplest form.")
            
        st.success(f"**Final Answer:** {final}")
        st.divider()

def solve_q5():
    st.header("Question 5: Matrix Operations over $Z_{10}$")
    st.write("**Objective:** Find the Determinant and Multiplicative Inverse of a matrix modulo 10.")
    st.write("**Formulas:**")
    st.latex(r"Det(A) = ad - bc")
    st.latex(r"A^{-1} = Det(A)^{-1} \cdot \begin{bmatrix} d & -b \\ -c & a \end{bmatrix} \pmod m")
    
    matrices = [
        ("A", [[3, 0], [1, 1]]),
        ("B", [[4, 2], [1, 1]])
    ]
    
    for name, mat in matrices:
        st.subheader(f"Solving for Matrix {name}")
        a, b, c, d = mat[0][0], mat[0][1], mat[1][0], mat[1][1]
        m = 10
        
        st.latex(f"{name} = \\begin{{bmatrix}} {a} & {b} \\\\ {c} & {d} \\end{{bmatrix}}")
        
        st.markdown("### Step 1: Calculate Determinant")
        det = (a * d) - (b * c)
        det_mod = det % m
        st.write(f"Using $ad - bc$:")
        st.latex(f"\\Delta = ({a})({d}) - ({b})({c}) = {det}")
        st.latex(f"\\Delta \\pmod{{10}} = {det_mod}")
        
        st.markdown("### Step 2: Find Modular Inverse of Determinant")
        st.write(f"We need to find $x$ such that ${det_mod} \cdot x \equiv 1 \pmod{{10}}$.")
        
        inv_det = mod_inverse(det_mod, m)
        if inv_det is None:
            st.error(f"**Conclusion:** $GCD({det_mod}, 10) \\neq 1$. The inverse does not exist. The matrix is singular over $Z_{{10}}$.")
            st.divider()
            continue
            
        st.latex(f"(\\Delta)^{{-1}} = {inv_det}")
        st.write(f"Check: ${det_mod} \\times {inv_det} = {det_mod * inv_det} \equiv 1 \pmod{{10}}$. (Valid)")
        
        st.markdown("### Step 3: Find Adjugate Matrix")
        st.write("Swap main diagonal elements ($a, d$), negate off-diagonal elements ($b, c$).")
        adj_a, adj_b, adj_c, adj_d = d, -b, -c, a
        st.latex(f"Adj(A) = \\begin{{bmatrix}} {adj_a} & {adj_b} \\\\ {adj_c} & {adj_d} \\end{{bmatrix}}")
        
        # Modulo the adjugate
        adj_a, adj_b = adj_a % m, adj_b % m
        adj_c, adj_d = adj_c % m, adj_d % m
        st.write(f"Reduce Adjugate modulo 10:")
        st.latex(f"Adj(A) \\pmod{{10}} = \\begin{{bmatrix}} {adj_a} & {adj_b} \\\\ {adj_c} & {adj_d} \\end{{bmatrix}}")
        
        st.markdown("### Step 4: Multiply Inverse Determinant by Adjugate")
        st.latex(f"A^{{-1}} = {inv_det} \\times \\begin{{bmatrix}} {adj_a} & {adj_b} \\\\ {adj_c} & {adj_d} \\end{{bmatrix}} \\pmod{{10}}")
        
        fin_a = (adj_a * inv_det) % m
        fin_b = (adj_b * inv_det) % m
        fin_c = (adj_c * inv_det) % m
        fin_d = (adj_d * inv_det) % m
        
        st.success("**Final Inverse Matrix:**")
        st.latex(f"\\begin{{bmatrix}} {fin_a} & {fin_b} \\\\ {fin_c} & {fin_d} \\end{{bmatrix}}")
        st.divider()

def solve_linear(q_num):
    st.header(f"Question {q_num}: Linear Congruences")
    
    problems = []
    if q_num == 6:
        st.write("Solving format: $ax \equiv b \pmod m$")
        problems = [("6.a", 3, 0, 4, 5), ("6.b", 4, 0, 4, 6)]
    else:
        st.write("Solving format: $ax + c \equiv b \pmod m$")
        problems = [("7.a", 3, 5, 4, 5), ("7.b", 4, 6, 4, 6)]

    for label, a, const, b, m in problems:
        st.subheader(f"Part {label}")
        if const != 0:
            st.latex(f"{a}x + {const} \\equiv {b} \\pmod{{{m}}}")
        else:
            st.latex(f"{a}x \\equiv {b} \\pmod{{{m}}}")

        curr_b = b
        if const != 0:
            st.markdown("**Step 1: Simplify Constant**")
            new_b = (b - const)
            curr_b = new_b % m
            st.write(f"Subtract {const} from both sides:")
            st.latex(f"{a}x \\equiv {b} - {const} \\equiv {new_b} \\equiv {curr_b} \\pmod{{{m}}}")
        
        st.markdown("**Step 2: Check Solvability (GCD Test)**")
        d = math.gcd(a, m)
        st.write(f"Calculate $d = GCD(a, m) = GCD({a}, {m}) = {d}$.")
        
        if curr_b % d != 0:
            st.error(f"**Conclusion:** Since $d={d}$ does not divide $b={curr_b}$, there are **NO Solutions**.")
            st.divider()
            continue
            
        st.write(f"Since $d={d}$ divides $b={curr_b}$, there are exactly **{d}** distinct solutions.")
        
        st.markdown("**Step 3: Simplify the Congruence**")
        a_p = a // d
        b_p = curr_b // d
        m_p = m // d
        st.write(f"Divide entire equation by $d={d}$:")
        st.latex(f"{a_p}x \\equiv {b_p} \pmod{{{m_p}}}")
        
        st.markdown(f"**Step 4: Find Modular Inverse of {a_p} mod {m_p}**")
        inv = mod_inverse(a_p, m_p)
        st.write(f"We need $k$ such that ${a_p} \cdot k \equiv 1 \pmod{{{m_p}}}$.")
        st.latex(f"Inverse = {inv}")
        
        st.markdown("**Step 5: Find Particular Solution ($x_0$)**")
        x0 = (inv * b_p) % m_p
        st.latex(f"x_0 = (Inverse \\times b') \\pmod{{m'}}")
        st.latex(f"x_0 = ({inv} \\times {b_p}) \\pmod{{{m_p}}} = {x0}")
        
        st.markdown("**Step 6: List All Solutions**")
        st.write(f"General solution: $x = x_0 + k \\cdot m'$ for $k = 0, 1, ..., {d-1}$.")
        
        solutions = []
        for k in range(d):
            val = x0 + (k * m_p)
            solutions.append(val)
            st.write(f"For $k={k}$: $x = {x0} + {k}({m_p}) = {val}$")
            
        st.success(f"**Final Answer:** $x \\equiv {set(solutions)} \pmod{{{m}}}$")
        st.divider()

def solve_q8():
    st.header("Question 8: Systems of Linear Congruences")
    st.write("**Objective:** Solve the system of equations modulo 7 using Cramer's Rule.")
    st.latex(r"\Delta = a_1 b_2 - a_2 b_1")
    st.latex(r"x = \Delta_x \cdot \Delta^{-1}, \quad y = \Delta_y \cdot \Delta^{-1}")
    
    systems = [
        ("8.a", 3, 2, 5, 4, 6, 4, 7),
        ("8.b", 7, 3, 3, 4, 2, 5, 7)
    ]
    
    for label, a1, b1, c1, a2, b2, c2, m in systems:
        st.subheader(f"System {label} (mod {m})")
        st.latex(f"\\begin{{cases}} {a1}x + {b1}y \\equiv {c1} \\\\ {a2}x + {b2}y \\equiv {c2} \\end{{cases}}")
        
        st.markdown("### Step 1: Calculate Determinant ($\Delta$)")
        det = (a1 * b2) - (a2 * b1)
        det_mod = det % m
        st.latex(f"\\Delta = ({a1})({b2}) - ({a2})({b1}) = {det}")
        st.latex(f"\\Delta \\equiv {det_mod} \\pmod{{{m}}}")
        
        st.markdown("### Step 2: Find Inverse of $\Delta$")
        inv_det = mod_inverse(det_mod, m)
        if inv_det is None:
            st.error("Determinant is not invertible. Cramer's rule fails.")
            continue
        st.write(f"Inverse of {det_mod} mod {m} is **{inv_det}**.")
        
        st.markdown("### Step 3: Calculate $\Delta_x$ and $\Delta_y$")
        dx = (c1 * b2) - (c2 * b1)
        dy = (a1 * c2) - (a2 * c1)
        dx_m = dx % m
        dy_m = dy % m
        
        st.write("**For $\Delta_x$ (Replace x-col with constants):**")
        st.latex(f"\\Delta_x = ({c1})({b2}) - ({c2})({b1}) = {dx} \\equiv {dx_m}")
        
        st.write("**For $\Delta_y$ (Replace y-col with constants):**")
        st.latex(f"\\Delta_y = ({a1})({c2}) - ({a2})({c1}) = {dy} \\equiv {dy_m}")
        
        st.markdown("### Step 4: Solve for x and y")
        x = (dx_m * inv_det) % m
        y = (dy_m * inv_det) % m
        
        st.latex(f"x = \\Delta_x \\cdot \\Delta^{{-1}} = {dx_m} \\cdot {inv_det} = {dx_m * inv_det} \\equiv {x} \\pmod{{{m}}}")
        st.latex(f"y = \\Delta_y \\cdot \\Delta^{{-1}} = {dy_m} \\cdot {inv_det} = {dy_m * inv_det} \\equiv {y} \\pmod{{{m}}}")
        
        st.success(f"**Final Solution:** $x \\equiv {x}, y \\equiv {y} \\pmod{{{m}}}$")
        st.divider()

# ==========================================
# SIDEBAR NAVIGATION
# ==========================================

st.sidebar.title("📚 Questions List")
st.sidebar.markdown("Select a question to view the solution.")

options = {
    "Q1: Euclidean Algorithm": solve_q1,
    "Q2: Extended Euclidean": solve_q2,
    "Q3: Modular Addition": lambda: solve_q3_q4(3),
    "Q4: Modular Multiplication": lambda: solve_q3_q4(4),
    "Q5: Matrix Operations": solve_q5,
    "Q6: Linear Equations": lambda: solve_linear(6),
    "Q7: Linear Eqs (+ Const)": lambda: solve_linear(7),
    "Q8: Systems of Equations": solve_q8
}

selection = st.sidebar.radio("Go to:", list(options.keys()))

# Run the selected function
if selection:
    options[selection]()