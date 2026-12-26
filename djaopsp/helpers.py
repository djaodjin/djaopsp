# Copyright (c) 2023, DjaoDjin inc.
# see LICENSE.
from urllib.parse import urlsplit

from django.core.exceptions import ValidationError
from django.core.validators import validate_domain_name


def as_percentage(val, total):
    return round(val * 100 / total) if total else 0


def as_valid_sheet_title(title):
    """
    Prevents 'Invalid character / found in sheet title' errors.
    """
    return title.replace('/', '-')


def normalize_domain(value):
    value = value.strip()
    try:
        if '://' in value:
            parsed = urlsplit(value)
            if parsed.scheme not in ('http', 'https') or parsed.username:
                raise ValueError()
            value = parsed.hostname or ''
        else:
            value = value.rsplit('@', 1)[-1]
        value = value.rstrip('.').encode('idna').decode('ascii').lower()
    except ValueError as err:
        raise ValidationError('Enter a valid domain name.') from err
    validate_domain_name(value)
    return value
