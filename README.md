Overview
The Log File Security Analyzer is a Python script designed to scan system log files and identify repeated failed login attempts.
The script parses log entries, extracts IP addresses associated with failed login events, and generates a count of suspicious activity. This project demonstrates foundational cybersecurity monitoring and log analysis skills.

Features
Reads and parses log files
Detects failed login attempts
Extracts IP addresses from log entries
Counts repeated attempts per IP
Displays structured output summary

Technologies Used
Python 3
File handling
String parsing
Collections module (Counter)

Purpose of the Project
This project demonstrates:
Log file parsing
Basic security monitoring concepts
Pattern detection
Data extraction from text files
Analytical problem solving
It simulates how entry-level SOC analysts or IT support teams review system logs for suspicious behavior.

Skills Demonstrated
Python scripting
Cybersecurity fundamentals
Log analysis
Data processing
Threat detection basics

How to Run
Ensure Python 3 is installed
Place a log file (e.g., sample_log.txt) in the project directory
Run:
Bash
python log_file_analyzer.py
Example Use Case
Detecting brute-force login attempts
Monitoring server authentication logs
Identifying suspicious IP activity
Future Improvements
Export results to CSV
Add timestamp filtering
Detect multiple attack patterns
Integrate email alert system

Author
Ntokozo Feliti
Cybersecurity and Automation Enthusiast
