"""Minimal JSON-schema-style validator (stdlib only).

Supports the subset this project uses: type, required, properties, items,
enum, minLength, pattern. Not a general JSON Schema implementation; it exists
so check definitions, findings, and audit results are validated without
third-party dependencies on any platform.
"""

from __future__ import annotations


class ValidationError(ValueError):
    pass


_TYPE_CHECKS = {
    "object": lambda v: isinstance(v, dict),
    "array": lambda v: isinstance(v, list),
    "string": lambda v: isinstance(v, str),
    "integer": lambda v: isinstance(v, int) and not isinstance(v, bool),
    "number": lambda v: isinstance(v, (int, float)) and not isinstance(v, bool),
    "boolean": lambda v: isinstance(v, bool),
}


def _validate(value, schema, path, errors):
    stype = schema.get("type")
    if stype:
        check = _TYPE_CHECKS.get(stype)
        if check is None:
            errors.append("%s: unknown schema type %r" % (path, stype))
            return
        if not check(value):
            errors.append("%s: expected %s, got %s" % (path, stype, type(value).__name__))
            return
    if "enum" in schema and value not in schema["enum"]:
        errors.append("%s: %r not in enum %r" % (path, value, schema["enum"]))
        return
    if stype == "string":
        if schema.get("minLength") and len(value) < schema["minLength"]:
            errors.append("%s: shorter than minLength %d" % (path, schema["minLength"]))
        if schema.get("pattern"):
            import re

            if not re.match(schema["pattern"], value):
                errors.append("%s: %r does not match pattern %s" % (path, value, schema["pattern"]))
    if stype == "object":
        props = schema.get("properties", {})
        for req in schema.get("required", []):
            if req not in value:
                errors.append("%s: missing required field %r" % (path, req))
        for key, subschema in props.items():
            if key in value:
                _validate(value[key], subschema, "%s.%s" % (path, key), errors)
        if schema.get("additionalProperties") is False:
            extra = set(value) - set(props)
            for key in sorted(extra):
                errors.append("%s: unexpected field %r" % (path, key))
    if stype == "array":
        item_schema = schema.get("items")
        if item_schema:
            for i, item in enumerate(value):
                _validate(item, item_schema, "%s[%d]" % (path, i), errors)
        if schema.get("minItems") and len(value) < schema["minItems"]:
            errors.append("%s: fewer than minItems %d" % (path, schema["minItems"]))


def validate(value, schema, path="$"):
    """Return a list of validation error strings (empty when valid)."""
    errors = []
    _validate(value, schema, path, errors)
    return errors
