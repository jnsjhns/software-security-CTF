# Hints — SensorNet Status Page

1. The script is served through Apache's CGI module (`mod_cgi`). CGI scripts
   receive several HTTP request headers as environment variables before Bash
   even runs your script. What happens if one of those headers contains more
   than just a value?

2. Look up "Shellshock" and CVE-2014-6271. The vulnerability lives in how old
   versions of Bash parse environment variables that look like function
   definitions.

3. Try sending a crafted `User-Agent` header with `curl -A`, containing a
   Bash function definition followed by a command of your choice — for
   example one that reads a file outside the web root.