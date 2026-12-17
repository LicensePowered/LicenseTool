class BoolValue:
  value: bool
  inverted: bool

  def __init__(self, value: bool, inverted: bool = False):
    self.value = value
    self.inverted = inverted

class SelectValue:
  options: list[str]
  active: int

  def __init__(self, options: list[str], *, active: int):
    self.options = options
    self.active = active
