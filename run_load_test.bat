@echo off
setlocal
if not exist results mkdir results
if not exist results\report_50 mkdir results\report_50
jmeter -n -t jmeter\PyTodo_Load_Test.jmx -l results\users_50.jtl -e -o results\report_50 -Jusers=50 -Jrampup=10 -Jduration=100 -Jthink=1000
endlocal
