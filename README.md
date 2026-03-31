SECURESHIELD: DECEPTION-BASED SECURITY 
MONITORING SYSTEM  
1. PROJECT OVERVIEW 
SecureShield is a proactive security system that uses "Deception" techniques to detect and neutralize early
stage intrusions. Rather to waiting for an actual vulnerability to be discovered, the system offers 
"Honeypots" intentionally deceptive elements that work as traps but appear appealing to illegal users. 
 
2. DESIGN OF MISLEADING COMPONENTS (HONEYPOTS) 
The INTERNAL ADMIN PORTAL (`/admin-login`) is the main deception element in this system.  
Important Design Elements:  
ENTICING URL: For high-value targets, the `/admin-login` link is typical.  
PROFESSIONAL UI: To boost its perceived worth, the login page is made to appear like a genuine 
internal tool with alerts regarding "authorized access" and "Computer Fraud and Abuse Act."  
TRAP MECHANISM :  There are no links to this page for average users.  
Because it suggests the user is looking for backdoors or brute-forcing common pathways, any traffic to 
this URL is automatically regarded as suspicious. 
 
3. ATTACK IDENTIFICATION & TRACING 
The technique uses both horizontal and vertical tracing to find suspicious activity:  
ROUTE TARGETING: To determine when the "trap" has been tripped, the application makes use of a 
Flask middleware and certain route logic. The honeypot flags any `GET` request as "Suspicious Visit."  
LOGIN TRACKING: `POST` requests are monitored by the system. Every unsuccessful attempt to use 
fictitious credentials is recorded, along with the attacker's particular usernames and passwords.  
IP ATTRIBUTION: The system is able to create a profile of the particular source of the danger because 
each interaction is linked to the requester's IP address. 
