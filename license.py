from values import *

text = ""

def update(options) -> None:
  global text

  out = ["mod@/Definitions"]

  for category in options:
    for option in options[category]:
      opt = options[category][option]

      if isinstance(opt, BoolValue):
        if opt.inverted:
          if not opt.value:
            out.append(f"mod@{category}/Non-{option}")
        elif opt.value:
          out.append(f"mod@{category}/{option}")

  val = ""

  for fn in out:
    with open(fn, 'r', encoding='utf-8', errors='surrogatepass') as f:
      val += f.read()
      val += "\n\n"

  text = val
