import random
import re
import shutil
import textwrap
from datetime import date, datetime
from typing import Dict, Iterable, List, Optional, Union

from .load_data import load_data

_CACHE: Optional[List[dict]] = None

MIN_WIDTH = 41

DEFAULT_POSTS = 1


class MymanPost:
    """
    A single 'my man' post, with its target and creation time.

    Formatted on demand: printing an instance shows the post wrapped to the
    current width followed by the target and the date, mirroring the R
    print method for objects of class 'myman'.
    """

    __slots__ = ("post", "man", "created")

    def __init__(self, post: str, man: str, created: Union[datetime, str]):
        self.post = post
        self.man = man
        self.created = created

    @property
    def date(self) -> str:
        return format_date(self.created)

    def format(self, width: Optional[int] = None) -> str:
        if width is None:
            width = default_width()
        if width < MIN_WIDTH:
            raise ValueError("'width' must be greater than 40")
        return format_post(self.post, self.man, self.created, width)

    def __str__(self) -> str:
        return self.format()

    def __repr__(self) -> str:
        return f"{type(self).__name__}({self.post!r})"

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, MymanPost):
            return NotImplemented
        return (
            self.post == other.post
            and self.man == other.man
            and self.created == other.created
        )

    def __hash__(self) -> int:
        return hash((self.post, self.man, self.created))


def default_width() -> int:
    """
    Returns the default wrapping width, as used by the R package.
    """
    return int(0.9 * shutil.get_terminal_size((80, 24)).columns)


def format_date(created: Union[datetime, str]) -> str:
    if isinstance(created, datetime):
        return created.strftime("%Y-%m-%d")
    if isinstance(created, date):
        return created.strftime("%Y-%m-%d")
    return str(created).strip().split(" ")[0]


def format_post(post: str, man: str, created: Union[datetime, str],
                width: Optional[int] = None) -> str:
    """
    Wraps a post and appends the target and date line.

    The attribution line is not wrapped, matching the R implementation.
    """
    if width is None:
        width = default_width()
    wrapped = textwrap.fill(post.strip(), width)
    return f"{wrapped}.\n\t -- about {man} on {format_date(created)}"


def posts(verbose: Optional[bool] = False) -> List[dict]:
    """
    Returns the underlying data set as a list of dictionaries.
    """
    global _CACHE
    if _CACHE is None:
        _CACHE = load_data(verbose=verbose)
    return _CACHE


def clear_cache() -> None:
    """
    Discards the cached data set.
    """
    global _CACHE
    _CACHE = None


def _target_levels(data: Iterable[dict]) -> List[str]:
    levels: Dict[str, None] = {}
    for record in data:
        levels[record["target"]] = None
    return list(levels)


def men() -> Dict[str, int]:
    """
    Returns the counts of all posts by target, in order of first appearance.
    """
    counts: Dict[str, int] = {}
    for record in posts():
        counts[record["target"]] = counts.get(record["target"], 0) + 1
    return counts


def _compile(pattern: str, ignore_case: bool) -> "re.Pattern":
    return re.compile(pattern, re.IGNORECASE if ignore_case else 0)


def _filter_target(data: List[dict], target: str,
                   ignore_case: bool) -> List[dict]:
    regex = _compile(target, ignore_case)
    targets = [t for t in _target_levels(data) if regex.search(t)]
    if not targets:
        return []
    selected = set(targets)
    return [record for record in data if record["target"] in selected]


def _match_post(data: List[dict], ind: str,
                ignore_case: bool) -> List[dict]:
    regex = _compile(ind, ignore_case)
    return [record for record in data if regex.search(record["quote"])]


def _as_post(record: dict) -> MymanPost:
    return MymanPost(record["quote"], record["target"], record["created"])


def myman(ind: Optional[Union[int, str]] = None,
          target: Optional[str] = None,
          posts: int = DEFAULT_POSTS,
          ignore_case: bool = False) -> List[MymanPost]:
    """
    Draws one or more 'my man' posts, optionally restricted by target.

    Args:
        ind: Optional 1-based index into the (target-filtered) data set, or a
            regular expression matched against the posts; if omitted a random
            sample is drawn.
        target: Optional regular expression matched against the targets.
        posts: Optional number of random posts to draw, defaults to one and
            is only used when 'ind' is omitted.
        ignore_case: Optional flag to match 'target' and 'ind' case
            insensitively, defaults to False.

    Returns:
        A list of MymanPost instances, empty if nothing matches.
    """
    data = _select(target, ignore_case)
    if not data:
        return []

    if ind is None:
        if posts < 0:
            raise ValueError("'posts' must be non-negative")
        if posts > len(data):
            raise ValueError(
                "cannot take a sample larger than the population "
                "when 'replace = FALSE'"
            )
        sampled = random.sample(data, posts)
        return [_as_post(record) for record in sampled]

    if isinstance(ind, bool):
        raise TypeError("'ind' must be an integer or a string")

    if isinstance(ind, int):
        if ind < 1 or ind > len(data):
            return []
        return [_as_post(data[ind - 1])]

    if isinstance(ind, str):
        return [_as_post(record) for record in _match_post(data, ind, ignore_case)]

    raise TypeError("'ind' must be an integer or a string")


def _select(target: Optional[str], ignore_case: bool) -> List[dict]:
    data = posts()
    if not data:
        return []
    if target:
        return _filter_target(data, target, ignore_case)
    return data
