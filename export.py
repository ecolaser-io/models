"""Makes the ONNX file a recipe describes, on a developer machine.

  python3 export.py <name>/recipe.json --out build/<name>

The official file as is, or an export of the upstream PyTorch weights in a
throwaway venv (build/<name>/venv, torch, ~900 MB), merged into one file.
Check it with the forge in the ecolaser repo before publishing it.
"""
import argparse
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
# onnxruntime matches the build the units run (ecolaser's
# rel/overlays/etc/vision_runtime.json): scores shift between versions.
PACKAGES = ["torch", "torchvision", "onnx", "onnxscript", "pyyaml", "tensorboard",
            "faster-coco-eval", "scipy", "onnxruntime==1.32.0", "opencv-python-headless"]


def export(recipe, out_dir, python="python3.14"):
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, f"{recipe['name']}.onnx")
    if "url" in recipe:
        run(["curl", "-fsSL", "-o", target, recipe["url"]])
        return target
    spec = recipe["export"]
    venv = os.path.join(out_dir, "venv")
    if not os.path.exists(venv):
        run([python, "-m", "venv", venv])
        run([f"{venv}/bin/pip", "install", "-q", *PACKAGES])
    repo = os.path.join(out_dir, "repo")
    if not os.path.exists(repo):
        run(["git", "clone", "-q", spec["repo"], repo])
    run(["git", "-C", repo, "checkout", "-q", spec["commit"]])
    weights = os.path.join(out_dir, os.path.basename(spec["weights_url"]))
    if not os.path.exists(weights):
        run(["curl", "-fsSL", "-o", weights, spec["weights_url"]])
    env = {**os.environ, "PYTHONPATH": os.path.join(HERE, "stubs")}
    run([f"{venv}/bin/python", spec["script"], "-c", spec["config"], "-r", weights],
        cwd=repo, env=env)
    exported = weights.removesuffix(".pth") + ".onnx"
    run([f"{venv}/bin/python", "-c",
         "import onnx, sys; m = onnx.load(sys.argv[1]); onnx.checker.check_model(m); "
         "onnx.save(m, sys.argv[2])", exported, target])
    return target


def run(command, **kwargs):
    subprocess.run(command, check=True, **kwargs)


def main(argv):
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("recipe")
    ap.add_argument("--out", required=True)
    ap.add_argument("--python", default="python3.14")
    args = ap.parse_args(argv)
    with open(args.recipe) as f:
        recipe = json.load(f)
    print(export(recipe, os.path.abspath(args.out), args.python))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
