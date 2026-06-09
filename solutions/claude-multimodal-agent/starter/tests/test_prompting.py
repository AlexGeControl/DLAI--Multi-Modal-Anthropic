"""Lesson 5 — prompt templates & tagged extraction. Offline."""

from __future__ import annotations

from claude_agent.prompting import (
    REVIEW_TEMPLATE,
    extract_tagged,
    remaining_placeholders,
    render,
)


def test_render_substitutes():
    assert render("Hi {{name}}!", name="Ann") == "Hi Ann!"


def test_render_repeats_and_multiple():
    assert render("{{a}}-{{a}}-{{b}}", a="1", b="2") == "1-1-2"


def test_remaining_placeholders():
    assert remaining_placeholders(render("{{a}} {{b}}", a="x")) == ["b"]


def test_extract_tagged_inline():
    assert extract_tagged('pre <json>{"x":1}</json> post', "json") == '{"x":1}'


def test_extract_tagged_multiline():
    assert extract_tagged("<r>\nline1\nline2\n</r>", "r") == "line1\nline2"


def test_extract_tagged_absent_returns_none():
    assert extract_tagged("nothing here", "json") is None


def test_review_template_renders_away_its_slot():
    assert "{{review}}" in REVIEW_TEMPLATE
    rendered = render(REVIEW_TEMPLATE, review="great phone")
    assert "{{review}}" not in rendered
    assert "great phone" in rendered
