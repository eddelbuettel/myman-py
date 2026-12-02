#!/usr/bin/env python3

import pytest

from myman import MymanPost, men, myman, posts
from myman.output_formatter import run_myman


class TestMyManIndex:
    """Test basic indexing."""

    def test_index_one(self):
        """Test that index 1 returns the expected value."""
        s = myman(ind=1)
        assert len(s) == 1
        assert str(s[0]) == (
            "My man looks like Pat Boone being tased.\n"
            "\t -- about Stephen Miller on 2026-07-16"
        )

    def test_zero_on_bad_target(self):
        """Test that an empty list is returned on a mismatched subset."""
        assert myman(target="abc123") == []

    def test_zero_on_bad_index(self):
        """Test that an empty list is returned on a mismatched subset."""
        assert myman(ind="abc123") == []


class TestMyManBehaviour:
    """Test the API against the R package."""

    def test_index_is_one_based(self):
        assert myman(ind=1)[0].post == posts()[0]["quote"]

    def test_index_out_of_range(self):
        assert myman(ind=0) == []
        assert myman(ind=9999) == []
        assert myman(ind=-1) == []

    def test_index_applies_to_target_subset(self):
        drawn = myman(ind=5, target="Miller")
        assert len(drawn) == 1
        assert drawn[0].man == "Stephen Miller"

    def test_index_subset_out_of_range(self):
        assert myman(ind=1000, target="Todd Blanche") == []

    def test_string_index_returns_all_matches(self):
        drawn = myman("maitre")
        assert len(drawn) > 1
        assert all("maitre" in post.post for post in drawn)

    def test_target_matches_whole_levels(self):
        assert {post.man for post in myman(target="Miller")} == {"Stephen Miller"}
        assert {post.man for post in myman(target="Kennedy")} == {"Robert F. Kennedy, Jr."}

    def test_target_is_case_sensitive(self):
        assert myman(target="miller") == []
        drawn = myman(target="miller", ignore_case=True)
        assert len(drawn) == 1
        assert drawn[0].man == "Stephen Miller"

    def test_posts_parameter(self):
        drawn = myman(target="Miller", posts=3)
        assert len(drawn) == 3
        assert all(post.man == "Stephen Miller" for post in drawn)

    def test_posts_too_large(self):
        with pytest.raises(ValueError):
            myman(target="Todd Blanche", posts=26)

    def test_posts_zero(self):
        assert myman(posts=0) == []

    def test_bad_index_type(self):
        with pytest.raises(TypeError):
            myman(ind=1.5)

    def test_equality_and_hash(self):
        a, b = myman(ind=1)[0], myman(ind=1)[0]
        assert a == b and hash(a) == hash(b)
        assert repr(a) == "MymanPost('My man looks like Pat Boone being tased')"


class TestMyManPrint:
    """Test the formatted output."""

    def test_wrapping(self):
        post = myman("maitre")[0]
        text = post.format(width=41)
        for line in text.splitlines()[:-2]:
            assert len(line) <= 41
        assert text.endswith("on 2026-08-27")

    def test_width_bounds(self):
        post = myman(ind=1)[0]
        with pytest.raises(ValueError):
            post.format(width=40)

    def test_trailing_period(self):
        assert myman(ind=1)[0].format(width=60).startswith(
            "My man looks like Pat Boone being tased.\n"
        )


class TestMyManData:
    """Test the posts and men accessors."""

    def test_posts(self):
        data = posts()
        assert len(data) >= 2409
        assert data[0]["quote"] == "My man looks like Pat Boone being tased"
        assert data[0]["target"] == "Stephen Miller"
        assert data[0]["date_obj"] == "2026-07-16 21:50:15.01"

    def test_men(self):
        counts = men()
        assert len(counts) >= 15
        assert sum(counts.values()) >= 2409
        assert counts["Stephen Miller"] == 700
        assert counts["Todd Blanche"] == 25
        assert list(counts)[:3] == [
            "Stephen Miller",
            "Robert F. Kennedy, Jr.",
            "Steven Cheung",
        ]


class TestRunMyman:
    """Test the convenience wrapper."""

    def test_run_myman(self):
        assert run_myman(ind=1) == str(myman(ind=1)[0])

    def test_run_myman_no_match(self):
        assert run_myman(target="abc123") == ""


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
