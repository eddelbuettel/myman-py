
## myman: Sequence of posts by Kevin Kruse starting with 'My man ...'

[![CI](https://github.com/eddelbuettel/myman-py/workflows/ci/badge.svg)](https://github.com/eddelbuettel/myman-py/actions?query=workflow%3Aci)
[![License](https://img.shields.io/badge/license-GPL%20%28%3E=%202%29-brightgreen.svg?style=flat)](https://opensource.org/license/gpl-2.0) 
[![pypi](https://img.shields.io/pypi/v/myman?color=3776ab)](https://pypi.org/project/myman/)
[![Last Commit](https://img.shields.io/github/last-commit/eddelbuettel/myman-py)](https://github.com/eddelbuettel/myman-py)

### Motivation

Starting on the afternoon of July 17, 2026, and lasting for one initial week, Kevin Kruse fired off
an astonishing array of over six hundred ninety eight BlueSky replies to [an initial post of
his][postone] featuring a certain government figure. Additional waves followed: [two][posttwo]
(August 12, 2026), [three][postthree] (August 17, 2026), [four][postfour] (August 27, 2026),
[five][postfive] (August 30, 2026), [six][postsix] (September 4, 2026), [seven][postseven]
(September 12, 2026), [eighth][posteight] (Septemer 16, 2026), [nine][postnine] (October 1, 2026),
[ten][postten] (October 4, 2026), [eleven][posteleven] (October 9, 2026), [twelve][posttwelve]
(October 14, 2026), [thirteen][postthirteen] (October 31, 2026), [fourteen][postfourteen] (November
10, 2026), [fifteen][postfifteen] (November 14, 2026), [sixteen][postsixteen] (November 29,
2026). The total now stands at two thousand five hundred fourty seven posts.

All posts start with "My man ..." and make for excellent input to a `fortunes`-like package. So this
small package obliges and offers a random draw each time its `myman()` function is called.  This
Python package benefits from the corresponding [R package][rpkg] and uses the csv file created and
packaged there.

The Python package mirrors the R package. Just as in R, `myman()` returns an object
for each draw, `posts` and `men` are available as auxiliary functions, and more
than one post can be drawn at a time. The data is read once and then cached.

### Example

```python
>>> from myman import myman, posts, men
>>> print(myman(ind=1)[0])                  # indexed draw
My man looks like Pat Boone being tased.
	 -- about Stephen Miller on 2026-07-16

>>> print(myman(target="Miller")[0])        # random draw against one target
My man looks like he carries a flask filled with ether.
	 -- about Stephen Miller on 2026-07-21

>>> for post in myman("maitre"):            # all posts mentioning a "maitre'd"
...     print(post, end="")
...
>>> myman(posts=3)                          # three random draws
>>> len(posts()), len(men())                # 2409 15
```

### Author

Dirk Eddelbuettel

### License

GPL (>= 2)

[postone]: https://bsky.app/profile/did:plc:cnpe7qvcyjrhm6w7w7e4atur/post/3mqum4mxsuk2g
[posttwo]: https://bsky.app/profile/kevinmkruse.bsky.social/post/3mstvbjpagca2
[postthree]: https://bsky.app/profile/kevinmkruse.bsky.social/post/3mtcpiw7gi22j
[postfour]: https://bsky.app/profile/kevinmkruse.bsky.social/post/3mu3pugs2yk2f
[postfive]: https://bsky.app/profile/kevinmkruse.bsky.social/post/3mudbzy5ksk25
[postsix]: https://bsky.app/profile/kevinmkruse.bsky.social/post/3muparqtdkk2w
[postseven]: https://bsky.app/profile/kevinmkruse.bsky.social/post/3mvdol6xu5k2s
[posteight]: https://bsky.app/profile/kevinmkruse.bsky.social/post/3mvnmq23nw22y
[postnine]: https://bsky.app/profile/kevinmkruse.bsky.social/post/3mwtx2jztkk2g
[postten]: https://bsky.app/profile/kevinmkruse.bsky.social/post/3mx333hlmdc2o
[posteleven]: https://bsky.app/profile/kevinmkruse.bsky.social/post/3mxgzqblov22r
[posttwelve]: https://bsky.app/profile/leftistwonk.bsky.social/post/3mxsfblcuh22d
[postthirteen]: https://bsky.app/profile/kevinmkruse.bsky.social/post/3mz6wwpjpmc2j
[postfourteen]: https://bsky.app/profile/kevinmkruse.bsky.social/post/3mzyicpp43c2m
[postfifteen]: https://bsky.app/profile/kevinmkruse.bsky.social/post/3n2cb5cvnrs2g
[postsixteen]: https://bsky.app/profile/kevinmkruse.bsky.social/post/3n3ildo42pk22

[rpkg]: https://github.com/eddelbuettel/myman
