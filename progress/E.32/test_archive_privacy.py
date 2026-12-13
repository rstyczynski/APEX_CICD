"""Exercise the shared result boundary without reading any native session data."""
import html
import json
import unittest
from archive_privacy import protect_api_item, protect_persisted


class PrivacyBoundary(unittest.TestCase):
    def test_unverified_result_siblings_and_unfamiliar_labels_are_absent(self):
        body = {'content': [{'type': 'text', 'text': 'Unfamiliar page label'}],
                'structuredContent': {'sibling': 'NEUTRAL_SIBLING_SENTINEL'},
                '_meta': {'private': 'NEUTRAL_METADATA_SENTINEL'},
                'attachments': [{'text': 'NEUTRAL_ATTACHMENT_SENTINEL'}]}
        api = {'type': 'mcpToolCall', 'server': 'cua_repl', 'id': 'unreviewed',
               'arguments': {'code': 'await opaqueWindow.getAXState();'},
               'timestamp': 'actual-association-retained', 'result': body,
               'error': {'extra': 'NEUTRAL_ERROR_SENTINEL'},
               'appContext': {'page': 'NEUTRAL_CONTEXT_SENTINEL'},
               'mcpAppUi': {'attachment': 'NEUTRAL_UI_SENTINEL'}}
        native = protect_api_item(api, {'reviewed-task'})
        persisted = protect_persisted('mcp__cua_repl.js', 'unreviewed', body, {'reviewed-task'})
        for result in (native, persisted):
            structured = json.dumps(result)
            rendered = html.escape(structured)
            for marker in ('Unfamiliar page label', 'NEUTRAL_SIBLING_SENTINEL',
                           'NEUTRAL_METADATA_SENTINEL', 'NEUTRAL_ATTACHMENT_SENTINEL',
                           'NEUTRAL_ERROR_SENTINEL', 'NEUTRAL_CONTEXT_SENTINEL', 'NEUTRAL_UI_SENTINEL'):
                self.assertNotIn(marker, structured)
                self.assertNotIn(marker, rendered)
            self.assertIn('redacted', structured)
        self.assertEqual(native['arguments'], api['arguments'])
        self.assertEqual(native['timestamp'], api['timestamp'])
        self.assertEqual(native['id'], api['id'])

    def test_reviewed_task_result_and_other_tools_remain_available(self):
        body = {'content': [{'type': 'text', 'text': 'REVIEWED_TASK_OUTPUT'}],
                'structuredContent': {'status': 'observed'}, '_meta': {'duration': 1}}
        item = {'type': 'mcpToolCall', 'server': 'cua_repl', 'id': 'reviewed-task', 'result': body}
        self.assertEqual(protect_api_item(item, {'reviewed-task'}), item)
        self.assertEqual(protect_persisted('mcp__cua_repl.js', 'reviewed-task', body, {'reviewed-task'}), body)
        self.assertEqual(protect_persisted('exec', 'unreviewed', body, set()), body)
        self.assertEqual(protect_api_item(item | {'server': 'another-tool'}, set()), item | {'server': 'another-tool'})


if __name__ == '__main__':
    unittest.main(verbosity=2)
