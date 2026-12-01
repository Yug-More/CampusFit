import math


SORT_OPTIONS = {
    "name": "College name: A–Z",
    "tuition_asc": "In-state tuition: Low to high",
    "tuition_desc": "In-state tuition: High to low",
    "graduation_desc": "Graduation rate: High to low",
    "earnings_desc": "Median earnings: High to low",
    "size_desc": "Student size: High to low",
}
RESULT_LIMITS = {"10": "10", "20": "20", "50": "50", "all": "All"}
SORT_FIELDS = {
    "tuition_asc": "tuition_in_state",
    "tuition_desc": "tuition_in_state",
    "graduation_desc": "graduation_rate",
    "earnings_desc": "median_earnings",
    "size_desc": "student_size",
}
TEXT_FIELDS = ("city", "state", "institution_type")
NUMBER_FIELDS = ("student_size", "tuition_in_state", "tuition_out_of_state",
                 "graduation_rate", "median_earnings")


def has_complete_data(college):
    """True when none of the college's details would show as Not available."""
    return (all(college[field] for field in TEXT_FIELDS)
            and all(college[field] is not None for field in NUMBER_FIELDS))


def get_filter_options(college_records):
    states = sorted({record["state"] for record in college_records if record["state"]})
    institution_types = sorted({record["institution_type"] for record in college_records
                                if record["institution_type"]})
    return states, institution_types


def validate_number(value, label, messages, maximum=None):
    if not value:
        return None
    try:
        number = float(value)
    except (ValueError, OverflowError):
        number = math.nan
    if not math.isfinite(number) or number < 0 or (maximum is not None and number > maximum):
        if maximum is None:
            messages.append(f"{label} must be a non-negative number. This filter was ignored.")
        else:
            messages.append(f"{label} must be a number from 0 to {maximum}. This filter was ignored.")
        return None
    return number


def validate_filters(query, states, institution_types):
    """Keep submitted values for the form, while returning safe filter values."""
    selected = {}
    for field in ("name", "city", "state", "institution_type", "maximum_tuition",
                  "minimum_graduation", "minimum_size", "maximum_size"):
        selected[field] = query.get(field, "").strip()
    selected["sort"] = query.get("sort", "name").strip()
    selected["limit"] = query.get("limit", "20").strip()
    selected["complete_only"] = "1" if query.get("complete_only", "").strip() == "1" else ""
    filters = dict(selected)
    messages = []
    for field, choices, label in (
        ("state", states, "state"),
        ("institution_type", institution_types, "institution type"),
    ):
        if selected[field] and selected[field] not in choices:
            messages.append(f"The selected {label} is unavailable in this dataset. This filter was ignored.")
            filters[field] = ""
    filters["maximum_tuition"] = validate_number(
        selected["maximum_tuition"], "Maximum in-state tuition", messages,
    )
    minimum_percentage = validate_number(
        selected["minimum_graduation"], "Minimum graduation rate", messages, maximum=100,
    )
    filters["minimum_graduation"] = None
    if minimum_percentage is not None:
        filters["minimum_graduation"] = minimum_percentage / 100
    filters["minimum_size"] = validate_number(
        selected["minimum_size"], "Minimum student enrollment", messages,
    )
    filters["maximum_size"] = validate_number(
        selected["maximum_size"], "Maximum student enrollment", messages,
    )
    if filters["minimum_size"] is not None and filters["maximum_size"] is not None:
        if filters["minimum_size"] > filters["maximum_size"]:
            messages.append("Minimum student enrollment must not exceed maximum student enrollment. Both enrollment filters were ignored.")
            filters["minimum_size"] = None
            filters["maximum_size"] = None
    if selected["sort"] not in SORT_OPTIONS:
        messages.append("Unknown sort option. Results are sorted by college name.")
        filters["sort"] = "name"
    if selected["limit"] not in RESULT_LIMITS:
        messages.append("Unknown results limit. Showing at most 20 results.")
        filters["limit"] = "20"
    return selected, filters, messages


def filter_colleges(college_records, filters):
    matching = []
    search_name = filters.get("name", "").strip().casefold()
    search_city = filters.get("city", "").strip().casefold()
    for college in college_records:
        if filters.get("complete_only") and not has_complete_data(college):
            continue
        if search_name not in college["name"].casefold():
            continue
        if search_city not in college["city"].casefold():
            continue
        if filters.get("state") and college["state"] != filters["state"]:
            continue
        if filters.get("institution_type") and college["institution_type"] != filters["institution_type"]:
            continue
        maximum_tuition = filters.get("maximum_tuition")
        if maximum_tuition is not None:
            if college["tuition_in_state"] is None or college["tuition_in_state"] > maximum_tuition:
                continue
        minimum_graduation = filters.get("minimum_graduation")
        if minimum_graduation is not None:
            if college["graduation_rate"] is None or college["graduation_rate"] < minimum_graduation:
                continue
        minimum_size = filters.get("minimum_size")
        maximum_size = filters.get("maximum_size")
        if minimum_size is not None or maximum_size is not None:
            student_size = college["student_size"]
            if student_size is None:
                continue
            if minimum_size is not None and student_size < minimum_size:
                continue
            if maximum_size is not None and student_size > maximum_size:
                continue
        matching.append(college)
    return matching


def sort_colleges(college_records, sort_option):
    by_name = sorted(college_records, key=lambda college: college["name"].casefold())
    if sort_option == "name":
        return by_name
    field = SORT_FIELDS[sort_option]
    available = [college for college in by_name if college[field] is not None]
    missing = [college for college in by_name if college[field] is None]
    available.sort(key=lambda college: college[field], reverse=sort_option != "tuition_asc")
    return available + missing


def limit_colleges(college_records, limit):
    if limit == "all":
        return list(college_records)
    return college_records[:int(limit)]
