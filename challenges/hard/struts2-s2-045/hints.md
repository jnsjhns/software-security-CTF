# Hints — Vulnerable Struts Apps

1. This application is built with Apache Struts2. Struts2 actions (URLs
   ending in `.action`) evaluate certain values using an internal expression
   language. Research CVE-2017-5638 and OGNL.

2. The vulnerability lives in how a specific HTTP request header is parsed
   before the action even runs. Which header carries metadata about the
   request body? What if its value isn't a normal MIME type at all?

3. Public proof-of-concept payloads for S2-045 exist online. You'll need one
   that builds an OGNL expression invoking `java.lang.ProcessBuilder` to run
   a system command, then writes the output back to the HTTP response.