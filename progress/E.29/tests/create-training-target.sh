# Source this file in the E.29 Bash session to keep the saved connection available.
source "$E29_PROGRESS/sprint-work/E.29/checks.sh" &&
E29_SQL_HOME="$E29_WORK/private/sqlcl" &&
python3 "$E29_PROGRESS/sprint-work/E.29/training_target.py" prepare "$E29_WORK"
