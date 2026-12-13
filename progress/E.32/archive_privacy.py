"""Whole-result privacy boundary shared by native API and persisted CUA exports."""
REDACTED = {'redacted': 'Unreviewed native-window result omitted as a unit for privacy, including metadata and attachments; call identity, arguments, timestamp and chronology retained. No unredacted completeness claim.'}


def protect_result(call_id, value, reviewed):
    return value if call_id in reviewed else dict(REDACTED)


def protect_api_item(item, reviewed):
    if item.get('type') != 'mcpToolCall' or 'cua' not in str(item.get('server', '')):
        return item
    if item.get('id') in reviewed:
        return item
    # Keep request identity and execution chronology, never unverified response/context fields.
    keep = ('type', 'id', 'server', 'tool', 'arguments', 'status', 'readOnlyHint',
            'durationMs', 'startedAtMs', 'completedAtMs', 'timestamp')
    protected = {key: item[key] for key in keep if key in item}
    protected['result'] = dict(REDACTED)
    if item.get('error') is not None:
        protected['error'] = dict(REDACTED)
    return protected


def protect_persisted(name, call_id, value, reviewed):
    return protect_result(call_id, value, reviewed) if 'cua_repl' in name else value
