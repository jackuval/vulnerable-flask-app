# Social Media Promotion Plan: Vulnerable Flask App Demo

**Objective:** Drive traffic to the "Anatomy of an Exploit" blog post and the GitHub repository. Showcase practical skills in vulnerability research, exploit development, and secure coding.

---

### Twitter/X Thread (1/5)

I wanted to do more than just write about security—I wanted to demonstrate it.

So I built a simple Flask web app with a classic command injection vulnerability, wrote an exploit to break it, and then used my own scanner tool to find the flaw.

This is the anatomy of an exploit. 🧵

[Link to Blog Post]

---

### Twitter/X Thread (2/5)

**Step 1: The Vulnerable Code.**

The flaw is simple but deadly. A single line in a Flask app that takes user input (`hostname`) and concatenates it directly into a system command using `os.popen()`.

It's a classic rookie mistake, and it's an open door for an attacker.

[Image of the vulnerable line of code from app.py]

---

### Twitter/X Thread (3/5)

**Step 2: The Exploit.**

With the door open, walking through is easy. Instead of a hostname, I send a malicious string: `8.8.8.8; ls -la`.

The server dutifully executes the `ping`, then moves on to the next command. The result? A full directory listing. I'm in.

[Image of the exploit script's output showing the directory listing]

---

### Twitter/X Thread (4/5)

**Step 3: Automated Detection.**

How do we prevent this? This is where my open-source tool, the Crypto-Debt Scanner, comes in.

I added a new regex rule to find this exact command injection pattern. One run of the scanner pinpoints the vulnerable line. This is how you automate security.

[Image of the Crypto-Debt Scanner's output highlighting the finding]

---

### Twitter/X Thread (5/5)

This entire project—the vulnerable app, the exploit, and the detailed write-up—is public and open source.

Build it, break it, and learn from it. That's the playbook.

**Blog Post:** [Link to "Anatomy of an Exploit"]
**GitHub Repo:** https://github.com/jack-uval/vulnerable-flask-app

#Cybersecurity #ExploitDev #Python #Flask #InfoSec #ProofOfWork
