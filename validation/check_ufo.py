"""Check the Type III 5F UFO's tree-level signs using only Python 3.

Read the FeynRules declarations without importing the UFO. The original
distribution includes a Python 2 object library. Coupling numbers may change
between exports, so identify each coefficient by particles and Lorentz tensor.
"""

import argparse
import ast
import cmath
import operator
from pathlib import Path


DEFAULT_UFO = Path(__file__).resolve().parents[1] / "TypeIII_NLO_5fns_UFO"
OPS = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul,
       ast.Div: operator.truediv, ast.Pow: operator.pow}


def declarations(path, constructor):
    """Read keyword arguments of assignments such as GC_1 = Coupling(...)."""
    result = {}
    for stmt in ast.parse(path.read_text(encoding="utf-8")).body:
        if not isinstance(stmt, ast.Assign) or not isinstance(stmt.value, ast.Call):
            continue
        call = stmt.value
        if isinstance(call.func, ast.Name) and call.func.id == constructor:
            result[stmt.targets[0].id] = {kw.arg: kw.value for kw in call.keywords}
    return result


def numeric(node, values):
    """Evaluate the arithmetic used by the selected UFO parameters and vertices."""
    if isinstance(node, ast.Constant):
        return node.value
    if isinstance(node, ast.Name):
        return values[node.id]
    if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.USub):
        return -numeric(node.operand, values)
    if isinstance(node, ast.BinOp):
        return OPS[type(node.op)](numeric(node.left, values), numeric(node.right, values))
    if isinstance(node, ast.Attribute) and isinstance(node.value, ast.Name):
        if node.value.id == "cmath" and node.attr == "pi":
            return cmath.pi
    if isinstance(node, ast.Call):
        args = [numeric(arg, values) for arg in node.args]
        if isinstance(node.func, ast.Name) and node.func.id == "complex":
            return complex(*args)
        if isinstance(node.func, ast.Attribute) and isinstance(node.func.value, ast.Name):
            if node.func.value.id == "cmath" and node.func.attr == "sqrt":
                return cmath.sqrt(*args)
    raise ValueError(f"Unexpected UFO expression {ast.dump(node)}")


class Parameters(dict):
    """Evaluate internal parameters on demand at one small, real muon mixing."""

    def __init__(self, path):
        super().__init__(MSigma=2000., ySigma1=0., ySigma2=0.0001, ySigma3=0.)
        self.parameters = declarations(path / "parameters.py", "Parameter")

    def __missing__(self, key):
        value = ast.literal_eval(self.parameters[key]["value"])
        if isinstance(value, str):
            value = numeric(ast.parse(value, mode="eval").body, self)
        self[key] = value
        return value


def check(path):
    p = Parameters(path)
    vertices = declarations(path / "vertices.py", "Vertex")
    tensors = declarations(path / "lorentz.py", "Lorentz")
    couplings = declarations(path / "couplings.py", "Coupling")
    y, v = p["ySigma2"], p["vev"]
    z = p["ee"] * v * y / (2 * p["sw"] * p["cw"] * p["MSigma"])
    # The relative corrections of order (v y / M)^2 are below 10^-9 here.
    expected = {
        ("sig__plus__", "mu__minus__", "H"): ("ProjP(2,1)", -1j*y),
        ("mu__plus__", "sig__minus__", "H"): ("ProjM(2,1)", -1j*y),
        ("sig__plus__", "mu__minus__", "Z"): ("Gamma(3,2,-1)*ProjM(-1,1)", 1j*z),
        ("mu__plus__", "sig__minus__", "Z"): ("Gamma(3,2,-1)*ProjM(-1,1)", 1j*z),
        ("ta__plus__", "ta__minus__", "H"): ("Identity(2,1)", -1j*p["MTA"]/v),
        ("Z", "Z", "H"): ("Metric(1,2)", 2j*p["MZ"]**2/v),
        ("W__minus__", "W__plus__", "H"): ("Metric(1,2)", 2j*p["MW"]**2/v),
    }
    if any(field.attr == "G0" for vertex in vertices.values()
           for field in vertex["particles"].elts):
        expected.update({
            ("sig__plus__", "mu__minus__", "G0"): ("ProjP(2,1)", -y),
            ("mu__plus__", "sig__minus__", "G0"): ("ProjM(2,1)", y),
            ("ta__plus__", "ta__minus__", "G0"): ("Gamma5(2,1)", p["MTA"]/v),
        })
    else:
        print("No G0 vertices in the export. Skipping the neutral Goldstone tests.")
    failed = False
    for vertex in vertices.values():
        fields = tuple(field.attr for field in vertex["particles"].elts)
        if fields not in expected:
            continue
        tensor, target = expected.pop(fields)
        ids = vertex["couplings"].values
        if len(ids) != 1 or len(vertex["lorentz"].elts) != 1:
            raise ValueError(f"Expected one Lorentz structure for {fields}")
        name = ids[0].attr
        structure = tensors[vertex["lorentz"].elts[0].attr]["structure"]
        actual = "".join(ast.literal_eval(structure).split())
        if actual != tensor:
            raise ValueError(f"{fields} uses {actual}, expected {tensor}")
        expr = ast.literal_eval(couplings[name]["value"])
        value = numeric(ast.parse(expr, mode="eval").body, p)
        ok = cmath.isclose(value, target, rel_tol=1e-7)
        print(f"{'PASS' if ok else 'FAIL'} {' '.join(fields)} ({name}) = {value:.8g}")
        if not ok:
            print(f"     expected {target:.8g}")
            failed = True
    if expected:
        raise ValueError(f"Missing vertices {list(expected)}")
    return int(failed)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ufo", type=Path, nargs="?", default=DEFAULT_UFO)
    args = parser.parse_args()
    if not (args.ufo / "vertices.py").is_file():
        parser.error(f"Pass the path to the unpacked UFO. No vertices.py in {args.ufo}")
    try:
        raise SystemExit(check(args.ufo))
    except (OSError, KeyError, ValueError, SyntaxError) as error:
        parser.error(f"Cannot check this UFO ({error})")
