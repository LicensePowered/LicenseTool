print()
print()

print("This software is provided completely as-is. The authors of this software should not be held responsible for any losses arising from it, including but not limited to: financial losses, security issues. If you do not want to continue, exit the program immediately.")

print()
print()

import pygame
import pyperclip

pygame.init()

pygame.display.set_caption("LicenseTool")

win = pygame.display.set_mode((800, 840))
font = pygame.font.Font("./fonts/ATUDA.ttf", 35)
font2 = pygame.font.Font("./fonts/ATUDA.ttf", 14)
font3 = pygame.font.Font("./fonts/Nexa Bold.otf", 15)
font4 = pygame.font.Font("./fonts/Nexa Light.otf", 15)
font5 = pygame.font.Font("./fonts/Inter-VariableFont_slnt,wght.ttf", 14)

import licensecreation as license
from values import *

config = {
  "Conditions": {
    "Anti-AI": BoolValue(True),
    "Anti-nuclear-facility": BoolValue(True),
    "Anti-(D)DOS": BoolValue(False)
  },
  "Obligations": {
    "Attribution": BoolValue(False),
    "Non-compete": SelectValue(["-",  "Project", "Licensor"], active=0),  # TODO Add a setting after this in a flex layout titled "Unless [ - / Inactive / Archived ] with default 0"
    "Non-liability  (as-is)": BoolValue(True),
    "Distinct branding": BoolValue(False)
  },
  "Misc": {
    "Patent Defense": BoolValue(True),
    "Non-commercial": BoolValue(False),
    "Non-DRM": BoolValue(False),
    "Exact Same Terms": BoolValue(False),
    "Comply with DRM": BoolValue(False)
  },
  "Upstream": {
    "Always PR": BoolValue(False),
    "All Rights To Original Creators": BoolValue(False)
  },
  "Technical": {
    "Non-embed": BoolValue(False)
  },
  "Action": {
    "Lie": BoolValue(False, True),
    "Sell": SelectValue(["-", "No", "If fork"], active=2),
    "Modify": BoolValue(True, True),
    "Adapt": BoolValue(True, True),
    "Trial": BoolValue(False),
    "Distribute": BoolValue(True, True),
    "Advertise": BoolValue(True, True)
  }
}

license_render = []

def relicense():
  global config, license_render

  license.update(config)
  license_render.clear()

  lines = license.text.splitlines()

  def add_line(line: list[str]) -> None:
    global license_render
    if len(line) > 0:
      license_render.append(font5.render(" ".join(line), True, (115, 115, 115), 25))

  for line in lines:
    words = line.split(" ")

    while True:
      for i in range(1, len(words)):
        line = " ".join(words[:i])
        if font5.size(line)[0] + 274 >= win.get_width():
          add_line(words[:i - 1])
          break
      else:
        break

      for _ in range(i - 1):
        words.pop(0)

    add_line(words)

fillsize = 3
fillgrad = pygame.Surface((fillsize, 2))

fillgrad.fill((13, 85, 190), (0, 0, fillsize, 1))
fillgrad.fill((13, 115, 190), (1, 0, 1, 1))
fillgrad.fill((193, 85, 190), (0, 1, fillsize, 1))

#fillgrad.set_at((0, 0), (255, 255, 255))
#
#for i in range(1, fillsize):
#  fillgrad.set_at((i, 0), (255, 255, 255))
#  fillgrad.set_at((0, i), (255, 255, 255))
#  fillgrad.set_at((fillsize - 1, fillsize - i), (255, 255, 255))
#  fillgrad.set_at((fillsize - i, fillsize - 1), (255, 255, 255))
#
#fillgrad.set_at((fillsize - 1, fillsize - 1), (255, 255, 255))

fillgrad = pygame.transform.smoothscale(fillgrad, (16, 16))

def render():
  win.fill((10, 10, 10))

  win.blit(font.render("LicenseTool", True, (255, 255, 255)), (22, 22))
  win.blit(font2.render("Let's get your license set up.", True, (255, 255, 255)), (22, 60))

  offset = 100

  for category in config:
    win.blit(font3.render(category, True, (255, 255, 255)), (44, offset + 3))

    offset += 18 + 4
    settings = config[category]

    for key in settings:
      pygame.draw.rect(win, (255, 255, 255), (22, offset, 18, 18), width=1)

      setting = settings[key]
      if isinstance(setting, BoolValue) and setting.value == True:
        win.blit(fillgrad, (23, offset + 1, 16, 16))

      win.blit(font4.render(key, True, (255, 255, 255)), (44, offset + 3))
      win.blit(font4.render(key, False, (255, 255, 255)), (45, offset + 3))

      offset += 18 + 4

    offset += 18 + 4

  offset = 100

  for line in license_render:
    win.blit(line, (274, offset))
    offset += line.get_height()

  pygame.display.update()

def click(event):
  offset = 100

  for category in config:
    offset += 18 + 4
    settings = config[category]

    for key in settings:
      x1 = 22
      y1 = offset
      x2 = x1+18
      y2 = y1+18

      if event.pos[0]>=x1 and event.pos[0]<=x2 and event.pos[1]>=y1 and event.pos[1]<=y2:
        setting = settings[key]
        if isinstance(setting, BoolValue):
          setting.value = not setting.value

        break

      offset += 18 + 4

    offset += 18 + 4

  relicense()
  render()

try:
  while True:
    event = pygame.event.wait(1)
    if event == None:
      continue
    elif event.type == pygame.ACTIVEEVENT or event.type == pygame.WINDOWSHOWN:
      render()
    elif event.type == pygame.MOUSEBUTTONDOWN:
      click(event)
    elif event.type == pygame.KEYDOWN:
      # Ctrl+C
      if event.unicode == '\x03':
        pyperclip.copy(license.text)
        print("License copied to clipboard")
    elif event.type == pygame.QUIT:
      print(2)
      break
finally:
  pygame.quit()
