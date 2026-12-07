import pytest
from pydantic import ValidationError

from reviewer.models import Category, ReviewComment, ReviewResult, Severity


def test_valid_comment_parses():
    c = ReviewComment.model_validate(
        {
            "path": "app.py",
            "line": 10,
            "severity": "high",
            "category": "bug",
            "message": "Possible None dereference",
        }
    )
    assert c.severity == Severity.HIGH
    assert c.category == Category.BUG
    assert c.line == 10
    assert c.suggestion is None


def test_rejects_line_zero():
    with pytest.raises(ValidationError):
        ReviewComment.model_validate(
            {
                "path": "app.py",
                "line": 0,
                "severity": "high",
                "category": "bug",
                "message": "Possible None dereference",
            }
        )


def test_high_severity_comment():
    result = ReviewResult(
        summary="Adds login endpoint",
        comments=[
            ReviewComment(
                path="auth.py",
                line=42,
                severity="high",
                category="security",
                message="SQL injection vulnerability detected.",
            )
        ],
    )
    assert result.has_blocking_issues


def test_low_severity_issues():
    result = ReviewResult(
        summary="Adds logging",
        comments=[
            ReviewComment(
                path="logger.py",
                line=15,
                severity="low",
                category="performance",
                message="Consider using a more efficient logging format.",
            )
        ],
    )
    assert not result.has_blocking_issues


def test_no_comments():
    result = ReviewResult(summary="No issues found", comments=[])
    assert not result.has_blocking_issues
