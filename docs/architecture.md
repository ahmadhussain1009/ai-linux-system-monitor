# High-Level Architecture

This project follows a layered system design for monitoring Linux system performance.

## System Flow

Linux System
↓
Bash Data Collection
↓
Python Processing
↓
Database Storage
↓
REST API
↓
Web Dashboard
↓
AI Analysis

## Description of Components

1. Linux System  
   Provides raw system data like CPU, RAM, and disk usage.

2. Bash Data Collection  
   Collects system metrics using Linux shell commands.

3. Python Processing  
   Processes and cleans raw data into structured format.

4. Database  
   Stores historical system performance data.

5. REST API  
   Connects backend data with frontend dashboard.

6. Web Dashboard  
   Displays system metrics in a user-friendly interface.

7. AI Analysis  
   Detects patterns and anomalies in system performance.
