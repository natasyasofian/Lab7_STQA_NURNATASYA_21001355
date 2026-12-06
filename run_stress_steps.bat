@echo off
setlocal
if not exist results mkdir results
for %%U in (5 10 25 50 100 200 400) do (
  set /a RAMP=%%U/5
  call jmeter -n -t jmeter\PyTodo_Load_Test.jmx -l results\stress_%%U.jtl -Jusers=%%U -Jrampup=%%U/5 -Jduration=30 -Jthink=0
)
endlocal
