
"""Generate quality reports for extracted opportunities."""

from opportunity_intelligence.models import Opportunity


FIELDS_TO_CHECK = [
    "description",
    "location",
    "eligibility",
    "requirements",
    "deadline",
    "application_url",
    "evidence"
]


def is_missing(value: object) -> bool:
    """Return whether a supported field value is empty or absent.

    Empty collections and whitespace-only strings represent missing
    information; values such as ``0`` and ``False`` remain meaningful.
    """

    if value is None:
        return True

    if isinstance(value, str):
        return not value.strip()

    if isinstance(value, list):
        return len(value) == 0

    return False


def build_quality_report(
    opportunities: list[Opportunity]
) -> dict[str, object]:
    """Summarize missing information across extracted opportunities."""

    total = len(opportunities)

    # Keep zero-count fields in the report so its shape stays stable even
    # when every record is complete (or the input is empty).
    missing_field_counts = {
        field: 0
        for field in FIELDS_TO_CHECK
    }

    records_needing_review = []

    for opportunity in opportunities:
        missing_fields = []

        for field in FIELDS_TO_CHECK:
            value = getattr(opportunity, field)

            if field == "deadline":
                # Preserve the original deadline wording as evidence that a
                # deadline exists even when it could not be normalized.
                value = value or opportunity.deadline_text

            if is_missing(value):
                missing_field_counts[field] += 1
                missing_fields.append(field)

        if missing_fields:
            records_needing_review.append({
                "title": opportunity.title,
                "organization": opportunity.organization,
                "source_url": str(opportunity.source_url),
                "missing_fields": missing_fields
            })

    return {
        "total_opportunities": total,
        "opportunities_needing_review": len(
            records_needing_review
        ),
        "missing_field_counts": missing_field_counts,
        "records_needing_review": records_needing_review
    }


