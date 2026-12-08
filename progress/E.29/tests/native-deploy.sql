set define on
-- Positional parameters are supplied by the single SQLcl invocation.
define DEFAULTS_FILE = '&1'
project deploy -file &2
