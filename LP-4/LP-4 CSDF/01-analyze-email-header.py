import re
import email
from email.parser import Parser

def analyze_email_header(header_text):
    """
    Parses a raw email header string and prints an analysis.

    Args:
        header_text (str): A string containing the full email header.
    """
    # Use the email library's Parser to process the header string
    # into a message object that's easy to work with.
    headers = Parser().parsestr(header_text)

    print("\n" + "="*20 + " Email Header Analysis " + "="*20)

    # --- 1. Extract Basic Information ---
    # We can now access header fields like a dictionary.
    print("\n[+] Basic Information:")
    print(f"  - From: {headers.get('From')}")
    print(f"  - To: {headers.get('To')}")
    print(f"  - Subject: {headers.get('Subject')}")
    print(f"  - Date: {headers.get('Date')}")

    # --- 2. Trace the Email's Path ---
    # 'Received' headers are added as the email travels from server to server.
    # To see the path from sender to receiver, we must read them from bottom to top.
    received_headers = headers.get_all('Received', [])
    
    print("\n[+] Email Trace Route (Sender to Recipient):")
    # We reverse the list to show the chronological path of the email.
    for i, header in enumerate(reversed(received_headers), start=1):
        print(f"\n  --- Hop {i} ---")
        # .strip() removes leading/trailing whitespace for cleaner output.
        print(f"    {header.strip()}")

    # --- 3. Extract IP Addresses to Find the Origin ---
    # We use a regular expression to find patterns that look like IP addresses.
    ip_pattern = re.compile(r'\b(?:\d{1,3}\.){3}\d{1,3}\b')
    originating_ip = None

    print("\n[+] IP Addresses Found in Path:")
    for header in reversed(received_headers):
        # Find all IP addresses in the current 'Received' header.
        ips_found = ip_pattern.findall(header)
        if ips_found:
            print(f"  - IPs in this hop: {', '.join(ips_found)}")
            # The first public IP we find in the path (reading from the bottom up)
            # is the most likely candidate for the original sender.
            if not originating_ip:
                # This is a simple check to ignore common private network IPs.
                for ip in ips_found:
                    if not ip.startswith(('192.168.', '10.', '172.16.')):
                        originating_ip = ip
                        break
    
    print("\n" + "="*18 + " Analysis Conclusion " + "="*19)
    if originating_ip:
        print(f"  Probable Originating IP: {originating_ip}")
    else:
        print("  No public originating IP could be determined.")
    
    print("="*61)


# --- Main execution block ---
if __name__ == "__main__":
    # A sample email header is provided here as a multi-line string for demonstration.
    # You can replace this with any email header you need to analyze.
    sample_header_for_lab = """\
Delivered-To: student.lab@university.edu
Received: by 2002:a05:620a:11a:b0:752:424c:41f8 with SMTP id t26csp315573qkl;
        Tue, 12 Oct 2025 02:40:10 -0700 (PDT)
X-Received: by 2002:a0c:e9c7:0:b0:56b:6b2:1a06 with SMTP id v7-mr8688432qvd.19;
        Tue, 12 Oct 2025 02:40:10 -0700 (PDT)
Return-Path: <project.sender@example-domain.com>
Received: from mail-server.example-domain.com (mail-server.example-domain.com. [203.0.113.41])
        by mx.google.com with SMTPS id h1-v6sor4403322qkh.25.2025.10.12.02.40.09
        for <student.lab@university.edu>;
        Tue, 12 Oct 2025 02:40:10 -0700 (PDT)
Received: from user-desktop ([10.1.1.123])
        (Authenticated sender: project.sender@example-domain.com)
        by mail-server.example-domain.com (ESMTPSA) with id a20so4932320qka.11
        for <student.lab@university.edu>; Tue, 12 Oct 2025 02:40:09 -0700 (PDT)
From: Project Sender <project.sender@example-domain.com>
To: Lab Student <student.lab@university.edu>
Subject: Lab Assignment Header Analysis
Date: Tue, 12 Oct 2025 10:10:05 +0000
Message-ID: <some-unique-id@mail.gmail.com>
"""

    analyze_email_header(sample_header_for_lab)
