def coerce_arguments(args: dict, schema: dict) -> dict:
    """Return a new dict with unambiguous values coerced to the declared types and defaults filled in."""
    res = args.copy()
    for name, spec in schema.items():
        if name not in args:
            if "default" in spec:
                res[name] = spec["default"]
            continue
        value = args[name]
        type_name = spec["type"]
        if isinstance(value, str):
            try:
                if type_name == "integer":
                    res[name] = int(value)
                elif type_name == "number":
                    res[name] = float(value)
                if type_name == "boolean":
                    if value.lower() in {"true", "yes", "1"}:
                        res[name] = True
                    elif value.lower() in {"false", "no", "0"}:
                        res[name] = False
            except (ValueError, OverflowError):
                pass
        elif type_name == "integer" and isinstance(value, float):
            if value.is_integer():
                res[name] = int(value)
    return res
