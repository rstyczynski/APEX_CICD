whenever sqlerror exit failure
alter pluggable database E4A open;
alter pluggable database E4B open;
alter pluggable database E4C open;
alter pluggable database E4I open;
alter pluggable database E24PDB open;
alter session set container=E24PDB;
@apxremov.sql
exit
