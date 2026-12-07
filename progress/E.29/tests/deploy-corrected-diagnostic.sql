set define on
define DEFAULTS_FILE = /Users/rstyczynski/projects/APEX_CICD/progress/E.29/tests/target-mapping.properties
define DEFAULTS_FILE
set echo on
project deploy -file artifact/e29-1.1.1.zip -verbose
