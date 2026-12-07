from enum import StrEnum

from pydantic import BaseModel, Field


class Severity(StrEnum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"


class Category(StrEnum):
    BUG = "bug"
    SECURITY = "security"
    PERFORMANCE = "performance"
    MAINTAINABILITY = "maintainability"
    TESTING = "testing"


class ReviewComment(BaseModel):
    path: str = Field(description="File path exactly as it appears in the diff.")
    line: int = Field(
        ge=1,
        description="Line number in the NEW version of the file (the right-hand side of the diff). "
        "Must be one of the line numbers shown in the diff.",
    )
    severity: Severity
    category: Category
    message: str = Field(description="What is wrong and why it matters, 1-3 sentences.")
    suggestion: str | None = Field(
        default=None, description="Optional code suggestion for fixing the issue on the line"
    )


class ReviewResult(BaseModel):
    summary: str = Field(description="A brief summary of the review result.")
    comments: list[ReviewComment] = Field(
        default_factory=list,
        description="Inline comments on specific lines. Empty list if no issues found.",
    )

    @property
    def has_blocking_issues(self) -> bool:
        """Check if there are any blocking issues in the review comments."""
        return any(comment.severity == Severity.HIGH for comment in self.comments)
