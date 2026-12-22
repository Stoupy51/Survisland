""" Draws one image per award from a Google Form CSV to match the in-game panel.

Usage, from the project's root: python -m others.awards_images <answers.csv> [config.json]

Images go to others/output/<CSV name>/. The nominees come from awards_command.py, so both always agree.
The font and block colors come from the Minecraft jar. Heads use Mojang skins, cached by texture in others/output/heads/.
"""
# Imports
import json
import os
import re
import sys
import urllib.request
from base64 import b64decode
from dataclasses import dataclass
from functools import cache
from io import BytesIO
from pathlib import Path
from zipfile import ZipFile

from PIL import Image, ImageDraw, ImageStat
from stouputils.typing import JsonDict

from others.awards_command import Award, Row, read_season
from user.modes.awards import BAR_COLORS

# Constants
type RGB = tuple[int, int, int]
MINECRAFT_JAR: Path = Path(os.environ["APPDATA"]) / ".minecraft/versions/26.4.1/26.4.1.jar"
""" Client jar the font and the block textures are read from. """
OUTPUT: Path = Path(__file__).with_name("output")
SCALE: int = 4
""" Image pixels per Minecraft pixel, upscaled without smoothing so the pixel font stays sharp. """
PAD: int = 9
BAR: int = 120
""" Length of the winner's bar, in Minecraft pixels. """
NAME_MAX: int = 150
""" Widest name before it wraps, in Minecraft pixels. """
HEAD: int = 13
""" Pixels a skin head takes before a name, with the space after it. """
LINE: int = 9
""" Height of a line of text in the default font. """
BACKDROP: RGB = (16, 16, 16)
GOLD: RGB = (255, 210, 74)
DESC: RGB = (201, 205, 214)
WHITE: RGB = (255, 255, 255)
FACE_SHADE: float = 0.8
""" Light Minecraft gives a block display's side faces, the ones the panel shows. """
RAIL_LIGHT: float = 0.4
""" Light of the gray rails behind the bars, lit at brightness 9 of 15. """


# Classes
@dataclass(frozen=True)
class Glyph:
	mask: Image.Image
	""" The glyph's whole cell, as an alpha mask. """
	top: int
	""" Pixels from the line's top to the cell's top, negative for capitals with an accent. """
	advance: int


# Functions
@cache
def glyphs() -> dict[str, Glyph]:
	""" The default font's bitmap glyphs, the first provider defining a character winning as in game. """
	found: dict[str, Glyph] = {" ": Glyph(Image.new("L", (1, 1)), top=0, advance=4)}
	with ZipFile(MINECRAFT_JAR) as jar:
		providers: list[JsonDict] = json.loads(jar.read("assets/minecraft/font/include/default.json"))["providers"]
		for provider in providers:
			chars: list[str] = provider["chars"]
			texture = provider["file"].removeprefix("minecraft:")
			sheet: Image.Image = Image.open(BytesIO(jar.read(f"assets/minecraft/textures/{texture}")))
			alpha: Image.Image = sheet.convert("RGBA").getchannel("A")
			width, height = alpha.width // len(chars[0]), alpha.height // len(chars)
			for row, line in enumerate(chars):
				for column, char in enumerate(line):
					if char == "\0" or char in found:
						continue
					mask: Image.Image = alpha.crop((column * width, row * height, (column + 1) * width, (row + 1) * height))
					box: tuple[int, int, int, int] | None = mask.getbbox()
					found[char] = Glyph(mask, top=7 - provider["ascent"], advance=(box[2] if box else 0) + 1)
	return found


def glyph(char: str) -> Glyph:
	return glyphs().get(char) or glyphs()["?"]


def text_width(text: str, *, bold: bool = False) -> int:
	return sum(glyph(char).advance + bold for char in text)


def wrap(text: str, width: int, *, bold: bool = False) -> list[str]:
	""" Lines of text that each fit in width pixels, broken between words. """
	lines: list[str] = [""]
	for word in text.split():
		candidate: str = f"{lines[-1]} {word}".strip()
		if lines[-1] and text_width(candidate, bold=bold) > width:
			lines.append(word)
		else:
			lines[-1] = candidate
	return lines


def draw_text(canvas: Image.Image, x: int, y: int, text: str, color: RGB, *, bold: bool = False, scale: int = 1) -> None:
	""" Draws text with the game's shadow and bold, its line's top left at (x, y), at scale times its size. """
	layer: Image.Image = Image.new("RGBA", (text_width(text, bold=bold) + 2, 14))
	for offset, tint in ((1, (color[0] // 4, color[1] // 4, color[2] // 4)), (0, color)):
		pen: int = offset
		for char in text:
			drawn: Glyph = glyph(char)
			for bold_offset in range(1 + bold):
				left, top = pen + bold_offset, 3 + drawn.top + offset
				layer.paste(tint, (left, top, left + drawn.mask.width, top + drawn.mask.height), drawn.mask)
			pen += drawn.advance + bold
	canvas.alpha_composite(layer.resize((layer.width * scale, layer.height * scale), Image.Resampling.NEAREST), (x, y - 3 * scale))


@cache
def block_color(block: str, light: float = FACE_SHADE) -> RGB:
	""" Average color of a block's texture, as lit on the panel. """
	with ZipFile(MINECRAFT_JAR) as jar:
		texture: Image.Image = Image.open(BytesIO(jar.read(f"assets/minecraft/textures/block/{block}.png"))).convert("RGB")
	red, green, blue = (round(channel * light) for channel in ImageStat.Stat(texture).mean)
	return red, green, blue


def skin_head(skin: Image.Image) -> Image.Image:
	""" Overlay the hat on the face, including partially transparent pixels.

	>>> skin = Image.new("RGBA", (64, 32))
	>>> skin.putpixel((8, 8), (0, 0, 255, 255))
	>>> skin.putpixel((40, 8), (255, 0, 0, 128))
	>>> skin_head(skin).getpixel((0, 0))
	(128, 0, 127, 255)
	"""
	face = skin.crop((8, 8, 16, 16))
	face.alpha_composite(skin.crop((40, 8, 48, 16)))
	return face


@cache
def head(username: str) -> Image.Image:
	with urllib.request.urlopen(f"https://api.mojang.com/users/profiles/minecraft/{username}", timeout=10) as response:
		uuid: str = json.load(response)["id"]
	with urllib.request.urlopen(f"https://sessionserver.mojang.com/session/minecraft/profile/{uuid}", timeout=10) as response:
		properties: list[JsonDict] = json.load(response)["properties"]

	encoded = next(prop["value"] for prop in properties if prop["name"] == "textures")
	textures: JsonDict = json.loads(b64decode(encoded))["textures"]
	if "SKIN" not in textures:
		with urllib.request.urlopen(f"https://mc-heads.net/avatar/{uuid}/8", timeout=10) as response:
			return Image.open(BytesIO(response.read())).convert("RGBA")

	texture = textures["SKIN"]["url"].rsplit("/", 1)[-1]
	path = OUTPUT / "heads" / f"{texture}.png"
	if path.exists():
		return Image.open(path).convert("RGBA")

	with urllib.request.urlopen(f"https://textures.minecraft.net/texture/{texture}", timeout=10) as response:
		face = skin_head(Image.open(BytesIO(response.read())).convert("RGBA"))
	path.parent.mkdir(parents=True, exist_ok=True)
	face.save(path)
	return face


def draw_award(award: Award, number: int) -> Image.Image:
	""" The panel of one award as the reveal leaves it, its width fitted to the content. """
	labels: list[list[str]] = [wrap(row.name, NAME_MAX - HEAD * len(row.mcs), bold=row.win) for row in award.rows]
	name_width: int = max(
		HEAD * len(row.mcs) + max(text_width(line, bold=row.win) for line in lines)
		for row, lines in zip(award.rows, labels, strict=True)
	)
	rows_width: int = name_width + 5 + BAR + 5 + max(text_width(f"{row.pct} %", bold=True) for row in award.rows)
	title: str = f"{number}. {award.title}"
	width: int = max(rows_width, 2 * text_width(title, bold=True), 220)
	desc: list[str] = wrap(award.desc, width)
	heights: list[int] = [max(14, LINE * len(lines) + 5) for lines in labels]

	canvas: Image.Image = Image.new("RGBA", (width + 2 * PAD, PAD + 26 + LINE * len(desc) + 8 + sum(heights) + PAD), BACKDROP)
	draw: ImageDraw.ImageDraw = ImageDraw.Draw(canvas)
	yellow: RGB = block_color("yellow_concrete")
	draw.rectangle((0, 0, canvas.width - 1, 0), fill=yellow)
	draw.rectangle((0, canvas.height - 1, canvas.width - 1, canvas.height - 1), fill=yellow)
	draw_text(canvas, (canvas.width - 2 * text_width(title, bold=True)) // 2, PAD, title, GOLD, bold=True, scale=2)
	draw.rectangle((PAD, PAD + 21, canvas.width - 1 - PAD, PAD + 21), fill=yellow)
	y: int = PAD + 26
	for line in desc:
		draw_text(canvas, (canvas.width - text_width(line)) // 2, y, line, DESC)
		y += LINE

	y += 8
	right: int = PAD + (width - rows_width) // 2 + name_width
	for index, (row, lines, height) in enumerate(zip(award.rows, labels, heights, strict=True)):
		draw_row(canvas, row, lines, right, y + height // 2, block_color(BAR_COLORS[index % len(BAR_COLORS)]))
		y += height
	return canvas.resize((canvas.width * SCALE, canvas.height * SCALE), Image.Resampling.NEAREST)


def draw_row(canvas: Image.Image, row: Row, lines: list[str], right: int, center: int, bar_color: RGB) -> None:
	""" A nominee's name right-aligned on right with its heads, then its bar and percentage, all centered on the height center. """
	for index, line in enumerate(lines):
		line_y: int = center - LINE * len(lines) // 2 + LINE * index
		x: int = right - text_width(line, bold=row.win) - (HEAD * len(row.mcs) if index == 0 else 0)
		for username in row.mcs if index == 0 else []:
			canvas.alpha_composite(head(username), (x, line_y))
			x += HEAD
		draw_text(canvas, x, line_y, line, GOLD if row.win else WHITE, bold=row.win)

	draw: ImageDraw.ImageDraw = ImageDraw.Draw(canvas)
	bar_x: int = right + 6
	end: int = bar_x + max(1, round(BAR * row.share))
	draw.rectangle((bar_x - 1, center - 5, bar_x + BAR, center + 4), fill=block_color("gray_concrete", FACE_SHADE * RAIL_LIGHT))
	if row.win:
		draw.rectangle((bar_x - 1, center - 5, end, center + 4), outline=GOLD)
	draw.rectangle((bar_x, center - 4, end - 1, center + 3), fill=bar_color)
	draw_text(canvas, end + 3, center - 4, f"{row.pct} %", GOLD if row.win else WHITE, bold=True)


def main(csv_path: str, config_path: Path) -> None:
	awards: list[Award] = read_season(csv_path, config_path).awards
	folder: Path = OUTPUT / Path(csv_path).stem
	folder.mkdir(parents=True, exist_ok=True)
	for number, award in enumerate(awards, 1):
		draw_award(award, number).save(folder / f"{number:02d} - {re.sub(r'[\\/:*?"<>|]', '', award.title)}.png")
	print(f"{len(awards)} images in {folder}", file=sys.stderr)


if __name__ == "__main__":
	main(sys.argv[1], Path(sys.argv[2]) if len(sys.argv) > 2 else OUTPUT.with_name("awards_config.json"))

