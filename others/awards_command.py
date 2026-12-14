""" Turns an awards Google Form CSV into one /data command a command block can run.

Usage: python awards_command.py <answers.csv> [config.json] > command.txt

The config, awards_config.json next to this script by default, maps each answer to its Minecraft username for the skin ("players").
It sets how many nominees an award keeps at most ("top").
Rows are never sorted by votes: they follow the form's numbering.
Awards are the numbered questions ("3 - Best Prémerge").
When the form asks which streamer each voter followed, votes are weighted so that every community weighs the same.
Without that question, every vote counts as one.
Positions are in blocks from the panel's bottom middle, and must match the row builders of `function/awards/build/`.
"""
# Imports
import csv
import json
import re
import sys
from collections import Counter, defaultdict
from dataclasses import asdict, dataclass, is_dataclass, replace
from pathlib import Path
from typing import Any

# Constants
COMMAND_LIMIT: int = 32767
""" Longest command a command block accepts. """
NARROW: dict[str, int] = {
	**dict.fromkeys("!.,:;|'i", 2), "l": 3, **dict.fromkeys(" tI[]", 4), **dict.fromkeys("fk<>\"()*{}", 5), **dict.fromkeys("@~", 7),
}
""" Advance in pixels of the default font's characters other than the usual 6. """
HEAD: int = 13
""" Pixels a player head takes in a label, with the space after it. """
WRAP_MARGIN: int = 20
""" Pixels taken off each wrap width: the width table is approximate, and a spare line costs less than an overlap. """
USERNAME: re.Pattern[str] = re.compile(r"\w{3,16}", re.ASCII)
""" A valid Minecraft username; any other answer gets no head nor mannequin, since one bad name voids the whole label. """
QUESTION: re.Pattern[str] = re.compile(r"\d+ - ")
""" Start of an award question's header, which the form numbers. """
GRADE: re.Pattern[str] = re.compile(r"(\d+)/(\d+)")
""" An answer to the season grade question ("17/20"). """
STREAMER_SHARE: float = 0.05
""" Share of an award's weighted votes that nominates a candidate when voters followed streamers. """
MIN_VOTERS: int = 2
""" Voters that nominate a candidate without streamers, since a single vote is only an honourable mention. """
SIDE_WIDTH: int = 126
""" Widest label in pixels that fits left of the bars; any wider and labels go above them. """
BLOCKS_PER_PX: float = 0.025 * 1.5
""" Size of a pixel of the names and percentages, drawn at scale 1.5. """
SIDE_BAR: float = 5.2
ABOVE_BAR: float = 9.0
""" Full bar lengths with names beside the bars, and with labels above them. """


# Classes
@dataclass(frozen=True)
class Row:
	""" One nominee of an award. """
	name: str
	mcs: list[str]
	""" Usernames of the players it names, empty for a moment of the season. """
	pct: int
	share: float
	""" Votes relative to the winner's, which sets the bar length. """
	win: bool
	y: float = 0.0
	""" Height of the bar's bottom. """


@dataclass(frozen=True)
class Award:
	title: str
	desc: str
	dlines: int
	layout: str
	""" "side" with names left of the bars, "above" with labels above them. """
	x: float
	""" Left edge of the bars, set so bars, labels and percentages are centered as a whole. """
	top: float
	""" Top of the highest row, where the header starts. """
	rows: list[Row]


@dataclass(frozen=True)
class Season:
	awards: list[Award]
	unmapped: set[str]
	""" Players named by a nominee with no valid username, shown without head nor mannequin. """
	grade: str
	""" Weighted average of the season's grades ("16.85/20"), empty when the form asks for none. """


# Functions
def snbt(value: Any) -> str:
	""" SNBT for dataclasses and plain JSON-like data: floats get an f suffix, booleans become bytes.

	>>> snbt({"a": [1.5, "x", True]})
	'{a:[1.500f,"x",1b]}'
	"""
	if is_dataclass(value) and not isinstance(value, type):
		return snbt(asdict(value))
	if isinstance(value, dict):
		return "{" + ",".join(f"{k}:{snbt(v)}" for k, v in value.items()) + "}"  # pyright: ignore[reportUnknownVariableType, reportUnknownArgumentType]
	if isinstance(value, list):
		return "[" + ",".join(snbt(v) for v in value) + "]"  # pyright: ignore[reportUnknownVariableType]
	if isinstance(value, bool):
		return "1b" if value else "0b"
	if isinstance(value, float):
		return f"{value:.3f}f"
	return json.dumps(value, ensure_ascii=False)


def text_width(text: str, *, bold: bool = False) -> int:
	""" Width in pixels of text in the default font, at scale 1.

	>>> text_width("Mathox"), text_width("Il a dit"), text_width("Mathox", bold=True)
	(33, 32, 39)
	"""
	return sum(NARROW.get(char, 6) + bold for char in text) - 1


def line_count(text: str, line_width: int, *, bold: bool = False) -> int:
	""" Lines a text display wrapping at line_width pixels shows the text on.

	>>> line_count("un deux trois", 40), line_count("", 40)
	(2, 1)
	"""
	lines, width = 1, -4
	for word in text.split():
		width += 4 + bold + text_width(word, bold=bold)
		if width > line_width:
			lines, width = lines + 1, text_width(word, bold=bold)
	return lines


def award(title: str, desc: str, rows: list[Row]) -> Award:
	""" Lays an award out: each row gets its own height, and the whole is centered on the panel. """
	labels: list[int] = [text_width(row.name, bold=row.win) + HEAD * len(row.mcs) for row in rows]
	tails: list[float] = [0.18 + BLOCKS_PER_PX * text_width(f"{row.pct} %", bold=True) for row in rows]
	dlines: int = line_count(desc, 360 - WRAP_MARGIN)
	if max(labels) <= SIDE_WIDTH:
		placed: list[Row] = [replace(row, y=0.5 + 0.62 * (len(rows) - 1 - index)) for index, row in enumerate(rows)]
		right: float = max(max(SIDE_BAR * row.share, 0.02) + tail for row, tail in zip(rows, tails, strict=True))
		left: float = -0.2 - BLOCKS_PER_PX * max(labels)
		return Award(title, desc, dlines, "side", x=-(left + right) / 2, top=placed[0].y + 0.36, rows=placed)

	heights: list[float] = [0.1 + 0.313 * (1 + line_count(row.name, 290 - WRAP_MARGIN - HEAD * len(row.mcs), bold=True)) for row in rows]
	placed = []
	y: float = 0.5
	for row, height in reversed(list(zip(rows, heights, strict=True))):
		placed.insert(0, replace(row, y=y))
		y += height + 0.25
	right = max(max(ABOVE_BAR * row.share, 0.02) + tail for row, tail in zip(rows, tails, strict=True))
	return Award(title, desc, dlines, "above", x=-right / 2, top=placed[0].y + heights[0], rows=placed)


def is_player_answer(answer: str, players: dict[str, str]) -> bool:
	""" Whether an answer names a player (head and mannequin) rather than a moment of the season.

	>>> is_player_answer("Martin (Ponk)", {}), is_player_answer("Jimmy joue son idol sur lui-même", {})
	(True, False)
	"""
	return answer in players or len(answer) <= 20


def award_rows(
	votes: dict[str, float], numbers: dict[str, int], top: int, players: dict[str, str], unmapped: set[str], *, weighted: bool,
) -> list[Row]:
	""" Nominees of one award, in a fixed order that never depends on the votes; adds to unmapped the players with no valid username.

	Args:
		numbers:  The form's number of each choice ("7 - Guill"), which orders the rows; unnumbered answers come last, alphabetically.
		weighted: Whether votes are weighted by streamer, which nominates by share of the votes instead of by voters.
	"""
	minimum: float = STREAMER_SHARE * sum(votes.values()) if weighted else MIN_VOTERS
	nominated: list[str] = [name for name in sorted(votes, key=lambda name: -votes[name]) if votes[name] >= minimum][:top]
	kept: list[str] = sorted(nominated, key=lambda name: (numbers.get(name, len(votes) + 1000), name.casefold()))
	total: float = sum(votes.values()) or 1
	best: float = max((votes.get(name, 0) for name in kept), default=0) or 1
	player_award: bool = all(is_player_answer(part.strip(), players) for name in kept for part in name.split("/"))
	rows: list[Row] = []
	for name in kept:
		parts: list[str] = [part.strip() for part in name.split("/")] if player_award else []
		unmapped |= {part for part in parts if not USERNAME.fullmatch(players.get(part, part))}
		rows.append(Row(
			name=" & ".join(parts) or name,
			mcs=[players.get(part, part) for part in parts if part not in unmapped],
			pct=round(100 * votes.get(name, 0) / total),
			share=votes.get(name, 0) / best,
			win=votes.get(name, 0) == best,
		))
	return rows


def read_season(csv_path: str, config_path: Path) -> Season:
	""" Awards, nominees and season grade of a form's answers, as the panel shows them. """
	config: dict[str, object] = json.loads(config_path.read_text(encoding="utf-8"))
	players: dict[str, str] = config.get("players", {})  # pyright: ignore[reportAssignmentType]
	top: int = config.get("top", 5)  # pyright: ignore[reportAssignmentType]

	with open(csv_path, encoding="utf-8", newline="") as file:
		rows: list[dict[str, str]] = list(csv.DictReader(file))
	columns: list[str] = list(rows[0])
	streamer_column: str | None = next((column for column in columns if "streamer" in column.casefold()), None)
	streamers: list[str] = [row[streamer_column] if streamer_column else "" for row in rows]
	counts: Counter[str] = Counter(streamers)
	weight: dict[str, float] = {s: 1 / max(1, n / len(counts)) if streamer_column else 1 for s, n in counts.items()}
	weight["Commu Survisland"] = 1
	for streamer, n in counts.items():
		import stouputils as stp
		stp.info(f"{streamer:>{max(len(x) for x in streamers)}}: {n:4d} votes, weight {weight[streamer]:.3f}", file=sys.stderr)

	awards: list[Award] = []
	unmapped: set[str] = set()
	for question in [column for column in columns if QUESTION.match(column)]:
		votes: defaultdict[str, float] = defaultdict(float)
		numbers: dict[str, int] = {}
		for streamer, row in zip(streamers, rows, strict=True):
			if answer := row[question].strip():
				*number, name = answer.split(" - ", 1)
				votes[name] += weight[streamer]
				if number and number[0].isdigit():
					numbers[name] = int(number[0])
		header, *desc = [line.strip() for line in question.splitlines() if line.strip()]
		title: str = header.split(" - ", 1)[1].strip()
		awards.append(award(title, " ".join(desc), award_rows(votes, numbers, top, players, unmapped, weighted=streamer_column is not None)))

	grade_column: str | None = next((column for column in columns if "une note" in column), None)
	grades: list[str] = [row[grade_column] if grade_column else "" for row in rows]
	return Season(awards, unmapped, grade=season_grade(grades, [weight[streamer] for streamer in streamers]))


def season_grade(answers: list[str], weights: list[float]) -> str:
	""" Weighted average of the "17/20" answers, ignoring the others, empty when there is none.

	>>> season_grade(["16/20", "", "18/20"], [1, 1, 0.5])
	'16.67/20'
	"""
	graded: list[tuple[float, re.Match[str]]] = [
		(weight, match) for answer, weight in zip(answers, weights, strict=True) if (match := GRADE.fullmatch(answer.strip()))
	]
	if not graded:
		return ""
	mean: float = sum(weight * int(match[1]) for weight, match in graded) / sum(weight for weight, _ in graded)
	return f"{mean:.2f}/{graded[0][1][2]}"


def main(csv_path: str, config_path: Path) -> None:
	season: Season = read_season(csv_path, config_path)
	command: str = f"data modify storage survisland:awards data set value {snbt({'awards': season.awards})}"
	if len(command) > COMMAND_LIMIT:
		sys.exit(f"The command is {len(command)} characters long, over the {COMMAND_LIMIT} a command block takes: lower 'top'.")

	sys.stdout.reconfigure(encoding="utf-8")  # pyright: ignore[reportAttributeAccessIssue, reportUnknownMemberType]
	print(command)
	print(f"{len(command)} characters, {len(season.awards)} awards", file=sys.stderr)
	if season.grade:
		print(f"Weighted season grade: {season.grade}", file=sys.stderr)
	if season.unmapped:
		print(f"No skin for {', '.join(sorted(season.unmapped))}: map them to usernames under 'players'", file=sys.stderr)


if __name__ == "__main__":
	main(sys.argv[1], Path(sys.argv[2]) if len(sys.argv) > 2 else Path(__file__).with_name("awards_config.json"))

