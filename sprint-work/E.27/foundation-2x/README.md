# Foundation 2.0.0 SQL fixture simulation

Derived from APEX_CICD tests/foundation_bridge.py and the E.14 bridge/window experiment. This is a standalone SQL simulation, not production APEX or a native SQLcl PROJECT artifact. Public contract: template/name greeting. History/settings and paired-write rollback are asserted independently on each line. GitHub Actions validates Oracle before its manual release job packages the exact source revision.

From a fresh isolated fixture schema, run sql/install.sql, tests/common.sql and tests/contract.sql with SQLPlus. tests/ci.sql shows the disposable Oracle FREEPDB1 SYS setup used by Actions. Never run it in a retained application schema.
