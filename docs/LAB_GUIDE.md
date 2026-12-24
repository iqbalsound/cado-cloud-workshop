> Converted from BS_CADO_Cloud_Lab_Guide_V4.docx.
> **Correction:** `docker kill` (Task 4) does not trigger an automatic restart. See [REPORT.md](../REPORT.md#6-known-issues-and-fixes).

# BS CADO Cloud Lab Guide: Launch Your First Cloud Server

Audience: BS Cloud Application Development and Operations (BS CADO), Semester I | Session length: 1 hour 15 minutes | Mentor: Iqbal Uddin Khan, Assistant Professor and BS/AD Program Coordinator, Department of Information Technology, Hamdard University Karachi | Paths: Path A, a virtual machine on your laptop (recommended), or Path B, the AWS Free Tier.

> **The big idea**
>
> Cloud is the platform that Cyber and AI both run on. Today you will touch all three: you will build and publish on the cloud, secure it like a cyber engineer, and use AI to automate it. Five small tasks, one server, one screenshot per task.

# 1. How to Use This Guide

## 1.1 Choose Your Path

| Item | Path A: Virtual Machine (recommended) | Path B: AWS Free Tier (optional) |
|---|---|---|
| What you use | VirtualBox with Ubuntu Server on your own laptop | A real EC2 server in the AWS console |
| Account needed | None | A new AWS account (Appendix A explains how) |
| Cost | Free | Free while you stay on the AWS Free plan |
| Internet | Needed to install and to download packages | Needed all the time |
| Best for | Everyone, especially if you do not have an AWS account yet | Students who already have an account and want the real cloud console |

Tasks 1 to 5 have a Path A section and a Path B section. Task 6 is a bonus task that runs on AWS only. The Linux commands are identical on both paths, so you will never fall behind because of the path you chose.

## 1.2 The 75-Minute Plan

| Time | Part | What happens |
|---|---|---|
| 0:00-0:21 | Welcome, mentor introduction, why Cloud, Cyber and AI, and why the BS CADO degree matters | Equal futures, one foundation. Choose your path. |
| 0:21-0:31 | Task 1: Launch your first cloud server | Log in and explore your server. |
| 0:31-0:39 | Task 2: Publish your own web page | Your name on a live web server. |
| 0:39-0:47 | Task 3: Secure your server | Firewall, SSH keys and log reading. |
| 0:47-0:57 | Task 4: Ship it in a container | Docker, three copies and self-healing. |
| 0:57-1:05 | Task 5: Let AI help you automate | An AI-written deploy script that you review and run. |
| 1:05-1:15 | AWS Free Tier, cloud hygiene, roadmap and closing | Create your AWS account, clean up, and plan your next 30 days. |
| Bonus | Task 6: Launch a web server on Amazon with one script | For AWS students, at home or if time allows (about 15 minutes). |

## 1.3 What You Need

- A Windows 10 or 11 laptop (64-bit) with at least 8 GB of RAM, 25 GB of free disk space and virtualization enabled (Path A).
- Task 0 completed before the session (Path A). It takes 30 to 40 minutes, and the Ubuntu download is about 3 GB.
- A free AI assistant account for Task 5 (any assistant you like).
- A way to take screenshots (Windows key plus Shift plus S).
## 1.4 Rules of the Lab

- Work only on your own server. Never scan or test anyone else's machine.
- Never share passwords, private keys (.pem files) or access keys in chats, screenshots or GitHub.
- Never run a command or script you do not understand. Ask, or ask an AI assistant to explain it first.
- Type commands carefully. Capital letters, spaces and quotes matter in Linux.
# 2. Task 0: Set Up Your Server (Do This Before the Session)

Path A only. If you chose Path B, skip to Appendix A and create your AWS account first. Time: 30 to 40 minutes. Goal: a running Ubuntu Server virtual machine that you can reach from Windows using SSH.

## 2.1 Check Your Laptop

Step 1: Open Task Manager. Press Ctrl, Shift and Esc together, then open the Performance tab and choose CPU.

Step 2: Look for virtualization. At the bottom right, Virtualization must say Enabled. If it says Disabled, restart the laptop, open the BIOS or UEFI settings and turn on Intel VT-x or AMD-V (SVM Mode). The key to open the BIOS differs by brand (often F2, F10, F12 or Delete).

## 2.2 Install VirtualBox

VirtualBox is free, open-source virtualization software (GPLv3) from Oracle. Version 7.2 is the current release series.

Step 1: Install. Open PowerShell and run the command below. If winget is not available, download the Windows installer from virtualbox.org instead.

```
winget install -e --id Oracle.VirtualBox
```

Step 2: Accept the defaults. Allow the driver installation if Windows asks, and restart if the installer requests it.

## 2.3 Download Ubuntu Server

Step 1: Open the download page. Go to ubuntu.com/download/server.

Step 2: Download the ISO. Choose Ubuntu Server 26.04 LTS for Intel or AMD 64-bit. The file is about 3 GB. Download it on a fast connection or copy it from a friend with a USB drive.

## 2.4 Create the Virtual Machine

Step 1: Start the wizard. Open VirtualBox and click New.

Step 2: Name and image. Name: cado-server. ISO Image: select the Ubuntu file you downloaded. Tick Skip Unattended Installation so you can see every installer step.

Step 3: Hardware. Base memory: 2048 MB. Processors: 2. Hard disk: 20 GB (a dynamically allocated virtual disk is fine). Click Finish.

## 2.5 Add Port Forwarding

Port forwarding lets your Windows laptop reach services inside the VM. Open Settings, then Network, then Adapter 1. Keep it attached to NAT, expand Advanced and click Port Forwarding. Add the three rules in the table below with the + button, then click OK twice.

| Name | Protocol | Host IP | Host Port | Guest Port |
|---|---|---|---|---|
| SSH | TCP | 127.0.0.1 | 2222 | 22 |
| HTTP | TCP | 127.0.0.1 | 8080 | 80 |
| APP | TCP | 127.0.0.1 | 8081 | 8081 |

Leave Guest IP empty. Using 127.0.0.1 as the Host IP means only your own laptop can reach the VM, which is safer.

## 2.6 Install Ubuntu Server

Step 1: Start the VM. Select cado-server and click Start. Choose Try or Install Ubuntu Server with the Enter key.

Step 2: Follow the installer. Use the arrow keys, Tab and Enter. Choose English and your keyboard layout, then the Ubuntu Server install type. Keep the default network, proxy, mirror and Use an entire disk options, and confirm the disk summary.

Step 3: Create your account. Your name: anything. Server name: cado-server. Username: student. Password: choose a strong one and write it down.

Step 4: Skip extras. Skip Ubuntu Pro. Tick Install OpenSSH server. Do not select any featured snaps.

Step 5: Finish. Wait for the installation to complete, choose Reboot now, and press Enter if the installer asks you to remove the installation medium. Log in at the VM console with your username and password.

Installer screens can look slightly different between versions. When in doubt, keep the default choice.

## 2.7 Connect From Windows With SSH

SSH (Secure Shell) is how engineers control servers all over the world. Open a new PowerShell window on Windows and run the command below. Type yes when asked about the fingerprint, then enter your password.

```
ssh -p 2222 student@127.0.0.1
```

If PowerShell says ssh is not recognized, open Settings, System, Optional features, click Add a feature and install OpenSSH Client.

> **Checkpoint 0**
>
> You see a welcome message that starts with Welcome to Ubuntu and a prompt like student@cado-server. Type exit to leave when you are done. You are ready for Task 1.

# 3. Task 1: Launch and Explore Your First Cloud Server (10 Minutes)

Pillar: Cloud. Goal: log in to a server and read what a cloud provider sells you: processors, memory, storage and a network address.

## 3.1 Path A: Virtual Machine

Step 1: Make sure the VM is running. Start cado-server in VirtualBox if it is stopped. You can minimize its window.

Step 2: Log in with SSH. In PowerShell run the command below.

```
ssh -p 2222 student@127.0.0.1
```

Step 3: Explore the server. Run each command below and read the output. They show the system, processors, memory, disk, network and uptime.

```
hostnamectl
nproc
free -h
df -h /
ip -brief address
uptime
```

Step 4: Refresh the package list. Run the command below. It downloads the list of available software, like checking an app store.

```
sudo apt update
```

## 3.2 Path B: AWS Free Tier

Step 1: Open EC2. Sign in to the AWS console, type EC2 in the search bar and open it, then click Launch instance.

Step 2: Name and image. Name: cado-server. Choose Ubuntu Server 26.04 LTS (or the newest Ubuntu LTS offered) as the image.

Step 3: Instance type. Choose the type that the console marks as Free tier eligible. It is commonly a small type such as t3.micro.

Step 4: Key pair. Click Create new key pair. Name: cado-key, type ED25519, format .pem. Save the file in a folder you will remember. This file is your private key: never share it.

Step 5: Network settings. Allow SSH traffic and choose My IP as the source. Keep the default 8 GiB of storage.

Step 6: Launch. Click Launch instance. When the Instance state is Running, select the instance and copy its Public IPv4 address.

Step 7: Connect. In PowerShell, go to the folder with the key. Restrict the key file permissions, then connect. Ubuntu images use the username ubuntu. Replace PUBLIC_IP with your address.

```
icacls .\cado-key.pem /inheritance:r /grant:r "$($env:USERNAME):R"
ssh -i .\cado-key.pem ubuntu@PUBLIC_IP
```

Step 8: Explore. Run the same exploration commands as in Path A, Step 3.

> **Checkpoint 1: take a screenshot**
>
> Your terminal showing the output of hostnamectl and free -h. Name the file task1.png.

What you learned: a cloud server is a Linux computer you control remotely. The numbers you saw (CPUs, memory, disk) are exactly what providers charge for by the hour.

# 4. Task 2: Publish Your Own Web Page (8 Minutes)

Pillar: Cloud. Goal: install a web server and publish a page with your name on it.

## 4.1 Both Paths: Install and Edit

Step 1: Install nginx. nginx (pronounced engine-x) is one of the most popular web servers in the world. Run the command below.

```
sudo apt install -y nginx
```

Step 2: Check that it runs. The first command shows the service status (press q to leave). The second asks the server for its headers: you should see HTTP/1.1 200 OK.

```
systemctl status nginx --no-pager
curl -I http://localhost
```

Step 3: Write your own page. Copy the whole block below into the terminal. Replace YOUR NAME with your real name before you press Enter.

```
sudo tee /var/www/html/index.html > /dev/null << 'EOF'
<!DOCTYPE html>
<html>
<head><title>My First Cloud Server</title></head>
<body style="font-family:Arial;text-align:center;margin-top:80px">
<h1>Hello from my cloud server!</h1>
<p>Built by YOUR NAME | BS CADO, Semester I</p>
</body>
</html>
EOF
```

## 4.2 Path A: Open It in Your Browser

On Windows, open a browser and go to http://localhost:8080. Port forwarding sends this request into the VM. You should see your page.

## 4.3 Path B: Open the Port First

Step 1: Edit the security group. In EC2, select your instance, open the Security tab and click the security group link. Choose Edit inbound rules, then Add rule: Type HTTP, Source Anywhere-IPv4. Click Save rules.

Step 2: Open the page. In a browser go to http:// followed by your public IP address. Use http, not https; some browsers add https automatically, so retype it if the page does not load.

> **Checkpoint 2: take a screenshot**
>
> Your browser showing your page with your name and the address bar visible. Name the file task2.png.

What you learned: a web server listens on a port (80 for HTTP) and sends files to anyone who asks. Opening or closing that port is a networking and security decision.

# 5. Task 3: Secure Your Server (8 Minutes)

Pillar: Cyber. Goal: add two layers of defense, a firewall and key-based login, and read the server log like a security analyst.

## 5.1 Both Paths: Turn On the Firewall

ufw (Uncomplicated Firewall) decides which network connections are allowed. Order matters: allow SSH first. If you turn the firewall on without allowing SSH, you lock yourself out.

Step 1: Install and allow. Run the commands below.

```
sudo apt install -y ufw
sudo ufw allow OpenSSH
sudo ufw allow 'Nginx HTTP'
```

Step 2: Enable and check. Type y when asked. Then read the status.

```
sudo ufw enable
sudo ufw status verbose
```

## 5.2 Path A: Log In With a Key Instead of a Password

A key pair has two parts. The public key is a lock you place on the server. The private key stays on your laptop and is the only thing that opens that lock. Run the next commands in a new PowerShell window on Windows, not inside the server.

Step 1: Create the key pair. Press Enter to accept the default location. Choose a passphrase you will remember.

```
ssh-keygen -t ed25519 -C "cado-student"
```

Step 2: Install the public key on the server. Run the command below (one long line). Enter your password one last time.

```
type $env:USERPROFILE\.ssh\id_ed25519.pub | ssh -p 2222 student@127.0.0.1 "mkdir -p ~/.ssh && chmod 700 ~/.ssh && cat >> ~/.ssh/authorized_keys && chmod 600 ~/.ssh/authorized_keys"
```

Step 3: Test it. Log in again. The server should now ask for your key passphrase (or nothing) instead of your account password.

```
ssh -p 2222 student@127.0.0.1
```

## 5.3 Path B: Review the Cloud Firewall

In AWS, the security group is a second firewall outside your server. Open it again and check that the SSH rule uses My IP, not Anywhere. Your .pem key pair is already your key-based login, so there is nothing more to install.

## 5.4 Both Paths: Read the Logs

Step 1: Who logged in. Run the command below to list the last logins.

```
last -n 5
```

Step 2: What happened at the SSH door. Run the command below to read the most recent SSH log lines. On an internet-facing AWS server you may see attempts from strangers within minutes of launch.

```
sudo journalctl -u ssh --no-pager | tail -n 15
```

> **Checkpoint 3: take a screenshot**
>
> The output of sudo ufw status verbose showing the rules and the status Active. Path A: also include a login that did not ask for your account password. Name the file task3.png.

What you learned: defense has layers: a firewall, strong authentication and logs. In a 2025 ISC2 workforce study, cloud security was named a top skills need by 36 percent of security teams, second only to AI.

# 6. Task 4: Ship It in a Container (10 Minutes)

Pillar: Cloud (DevOps). Goal: package your page in a container, run three copies and watch one repair itself.

A container image is like a recipe with all the ingredients included; a container is the dish made from it. You can make as many dishes as you like from one recipe.

## 6.1 Both Paths: Install Docker

Step 1: Install and start. Run the commands below.

```
sudo apt install -y docker.io
sudo systemctl enable --now docker
```

Step 2: Let your user run Docker. Add yourself to the docker group, then log out and log in again so the change takes effect.

```
sudo usermod -aG docker $USER
exit
```

After exit, reconnect with SSH (Path A: ssh -p 2222 student@127.0.0.1, Path B: your ssh -i command). Then test Docker.

```
docker run --rm hello-world
```

## 6.2 Both Paths: Run Your First Container

Step 1: Prepare your page. Create a folder and a page for the container to serve.

```
mkdir -p ~/site
echo '<h1>Hello from a container!</h1>' > ~/site/index.html
```

Step 2: Open the firewall for the app port. Run the command below.

```
sudo ufw allow 8081/tcp
```

Step 3: Run the container. The backslash at the end of a line means the command continues on the next line. The restart option tells Docker to bring the container back if it stops.

```
docker run -d --name web1 --restart unless-stopped \
  -p 8081:80 -v ~/site:/usr/share/nginx/html:ro \
  nginx:stable-alpine
```

Step 4: Test it. Run the command below. You should see your heading.

```
curl http://localhost:8081
```

Path A: open http://localhost:8081 in your Windows browser. Path B: add an inbound rule for Custom TCP port 8081 (as in Task 2) and open http://PUBLIC_IP:8081.

## 6.3 Both Paths: Scale Out and Self-Heal

Step 1: Start two more copies. Run the commands below. Each copy uses a different port.

```
docker run -d --name web2 --restart unless-stopped \
  -p 8082:80 -v ~/site:/usr/share/nginx/html:ro \
  nginx:stable-alpine
docker run -d --name web3 --restart unless-stopped \
  -p 8083:80 -v ~/site:/usr/share/nginx/html:ro \
  nginx:stable-alpine
```

Step 2: Check all three. The first command prints the first line from each copy. The second lists your running containers.

```
for p in 8081 8082 8083; do curl -s localhost:$p; done
docker ps
```

Step 3: Break something on purpose. Kill web1, wait three seconds and look again. The restart policy should bring it back.

```
docker kill web1
sleep 3
docker ps
```

If web1 does not return, start it with docker start web1. Big systems use orchestrators such as Kubernetes to do this automatically for thousands of containers.

Step 4: Clean up. Remove the containers when you finish.

```
docker rm -f web1 web2 web3
```

> **Checkpoint 4: take a screenshot**
>
> The output of docker ps showing three running containers (before you clean up). Name the file task4.png.

What you learned: containers make applications portable and easy to copy, and restart policies give you basic self-healing. This is the foundation of modern DevOps.

# 7. Task 5: Let AI Help You Automate (8 Minutes)

Pillar: AI. Goal: use an AI assistant to write a deployment script, review it like an engineer, run it, and prove that one command rebuilds your server setup.

> **Golden rule**
>
> AI helps, but you are responsible for everything you run. Never run a script you cannot explain.

## 7.1 Both Paths: Ask the AI

Step 1: Open an AI assistant. Use any free AI assistant you like.

Step 2: Paste this prompt. Replace YOUR NAME with your name before sending.

```
Write a Bash script for Ubuntu Server LTS that:
1. installs nginx and ufw,
2. allows OpenSSH and Nginx HTTP in the firewall,
3. enables the firewall without prompting,
4. writes an HTML page that shows YOUR NAME and
   BS CADO Semester I,
5. enables and starts nginx.
Use set -euo pipefail and put a comment on every
line. Do not delete any files.
```

## 7.2 Review Like an Engineer

Read the script before you run it. Use this checklist.

| Check | What a safe script looks like |
|---|---|
| No dangerous deletes | No rm -rf and no commands that remove folders you did not create. |
| No blind downloads | No curl or wget piped into a shell (for example curl ... \| sh). |
| No secrets | No passwords, keys or tokens written in the script. |
| Firewall order | SSH is allowed before the firewall is enabled. |
| You understand it | You can explain every line. Ask the AI to explain any line you do not understand. |

## 7.3 Run It

Step 1: Save the script. Create the file with the nano editor. Paste the script, press Ctrl+O then Enter to save, and Ctrl+X to exit.

```
nano deploy.sh
```

Step 2: Make it executable and run it. Replace YOUR_NAME with your first name (no spaces).

```
chmod +x deploy.sh
./deploy.sh YOUR_NAME
```

Step 3: Prove the rebuild. Delete your page, refresh the browser (you will see an error or the default page), then run the script again. Your page returns in seconds.

```
sudo rm /var/www/html/index.html
./deploy.sh YOUR_NAME
```

Step 4: Compare. Compare your AI's script with the reference script in Appendix B. They do not need to be identical, but they must do the same job safely.

> **Checkpoint 5: take a screenshot**
>
> Your script running to the final Done message, and the rebuilt page in your browser. Name the file task5.png.

What you learned: automation turns manual work into a repeatable script, and AI speeds up writing but cannot replace your judgment. This idea is called infrastructure automation, and you will study it in your degree.

# 8. Task 6 (Bonus, AWS): Launch a Web Server on Amazon With One Script

Pillar: Cloud (automation). Time: about 15 minutes. Path B only. Do this in class if you finish early, or at home. Goal: launch a server on Amazon that configures itself from a single script, with no commands typed on the server.

When you launch an EC2 instance you can attach a script called user data. Amazon runs it automatically, as the root user, the first time the server boots. That is why the script below does not use sudo. This is how real teams build identical servers again and again.

## 8.1 Prepare the Script

Step 1: Copy the script. Copy the whole script below into a text editor such as Notepad. It starts with #! on the first line: that line is required.

Step 2: Put your name in. Change YOUR NAME to your real name. Keep the quotation marks.

```
#!/bin/bash
# aws-webserver.sh - EC2 user data: one script, one web server.
# EC2 runs user data as root at first boot: no sudo needed.
set -eu
export DEBIAN_FRONTEND=noninteractive
 
STUDENT_NAME="YOUR NAME"
 
apt-get update -y
apt-get install -y nginx
 
# Ask the EC2 metadata service (IMDSv2) about this server.
TOKEN=$(curl -sf --max-time 3 -X PUT \
  "http://169.254.169.254/latest/api/token" \
  -H "X-aws-ec2-metadata-token-ttl-seconds: 60" || true)
meta() {
  curl -sf --max-time 3 \
    -H "X-aws-ec2-metadata-token: ${TOKEN}" \
    "http://169.254.169.254/latest/meta-data/$1" || echo "unknown"
}
INSTANCE_ID=$(meta instance-id)
ZONE=$(meta placement/availability-zone)
TYPE=$(meta instance-type)
 
cat > /var/www/html/index.html << HTML
<!DOCTYPE html>
<html>
<head><title>My Server on Amazon</title></head>
<body style="font-family:Arial;text-align:center;margin-top:60px">
<h1>Hello from Amazon!</h1>
<p>Built by ${STUDENT_NAME} | BS CADO, Semester I</p>
<p>Server ID: ${INSTANCE_ID}</p>
<p>Zone: ${ZONE} | Type: ${TYPE}</p>
<p>This server was built by one script. No clicks.</p>
</body>
</html>
HTML
 
systemctl enable --now nginx
echo "aws-webserver.sh finished"
```

Read it before you use it. The script installs nginx, asks the Amazon metadata service for the server's ID, zone and type, writes a web page that shows them, and starts nginx. It contains no passwords or keys. User data is not secret: never put passwords or keys in it.

## 8.2 Launch the Server

Step 1: Start the wizard. In the AWS console open EC2 and choose Launch instance. Name: cado-web-script.

Step 2: Image and type. Choose Ubuntu Server 26.04 LTS (or the newest Ubuntu LTS offered) and the instance type marked Free tier eligible.

Step 3: Key pair. Choose the cado-key pair you created in Task 1. You only need it if you want to log in to investigate.

Step 4: Network settings. Tick Allow HTTP traffic from the internet. Keep Allow SSH traffic with the source set to My IP.

Step 5: Paste the script. Scroll down and expand Advanced details. Scroll to the User data box and paste your edited script. Leave the base64 option unticked; the console encodes it for you.

Step 6: Launch. Choose Launch instance. When the Instance state is Running, copy the Public IPv4 address.

Step 7: Be patient. Running does not mean finished. The script needs about 2 to 3 minutes to install nginx and write the page. Then open http:// followed by your public IP in a browser.

> **Checkpoint 6: take a screenshot**
>
> Your browser showing the Hello from Amazon page with your name, the server ID and the zone. Name the file task6.png.

## 8.3 If the Page Does Not Load

- Wait another minute, then refresh. Use http, not https.
- In the security group, check that an inbound HTTP rule (port 80) exists.
- Connect with SSH (as in Task 1) and read what the script did with the first command below. The second command shows whether the boot process finished.
```
sudo tail -n 40 /var/log/cloud-init-output.log
sudo cloud-init status --long
```

## 8.4 The Cloud Challenge

Launch a second instance with exactly the same script, for example named cado-web-script-2. When it is ready, open both pages side by side. The pages are identical except for the server ID. You have just seen the power of automation: one recipe, many identical servers.

User data runs only at the first boot, so restarting an instance does not repeat it.

## 8.5 Clean Up

In EC2 select both instances, choose Instance state, then Terminate instance. This stops them from using your credits.

What you learned: automation at launch (often called bootstrapping) is the first step towards infrastructure as code. Tools such as Terraform and CloudFormation do the same thing for whole data centers, and you will study them in your degree.

# 9. Submit and Reflect

| File | What it shows |
|---|---|
| task1.png | hostnamectl and free -h output |
| task2.png | Your web page with your name and the address bar |
| task3.png | ufw status verbose showing Active (and key login on Path A) |
| task4.png | docker ps with three running containers |
| task5.png | deploy.sh finishing and the rebuilt page |
| task6.png (bonus) | Your Amazon page showing the server ID and zone |

Submit the five screenshots as your instructor directs. Then answer these three questions in two lines each: (1) Which task surprised you most, and why? (2) Where did cloud, cyber and AI meet in today's lab? (3) What will you practice this week?

## 9.1 Shut Down Properly

- Path A: inside the server run sudo poweroff, then close VirtualBox. In VirtualBox you can take a snapshot to save your progress.
- Path B: in EC2 select your instance, choose Instance state, then Terminate instance, so you do not use up your credits.
# 10. Command Cheat Sheet

| Command | What it does |
|---|---|
| ssh -p 2222 student@127.0.0.1 | Log in to your VM (Path A) |
| hostnamectl | Show the server's name and operating system |
| free -h | Show memory in a readable format |
| df -h / | Show disk space |
| sudo apt update | Refresh the list of available software |
| sudo apt install -y nginx | Install the nginx web server |
| systemctl status nginx | Check whether a service is running |
| curl -I http://localhost | Ask a web server for its headers |
| sudo ufw status verbose | Show firewall rules |
| ssh-keygen -t ed25519 | Create a key pair |
| docker ps | List running containers |
| docker kill web1 | Stop a container abruptly |
| sudo tail -n 40 /var/log/cloud-init-output.log | Read what a user data script did at boot (Task 6) |
| sudo poweroff | Shut the server down |

# 11. Troubleshooting

| Problem | What to try |
|---|---|
| VirtualBox says it cannot start a 64-bit VM | Virtualization is off. Enable Intel VT-x or AMD-V in the BIOS. If Windows features such as Hyper-V are on, VirtualBox still works but may run slower. |
| ssh says connection refused (Path A) | Check that the VM is running and the SSH port forwarding rule (host 2222, guest 22) exists. Inside the VM run: sudo systemctl status ssh. |
| ssh says permission denied (Path B) | Use the username ubuntu, the correct .pem file and the current public IP. The IP can change after a stop and start. |
| The web page does not load | Check the firewall (sudo ufw status), the port forwarding rule (Path A) or the security group rule (Path B), and use http rather than https. |
| docker says permission denied | Log out and log in again after adding your user to the docker group, or put sudo in front of the command. |
| apt says it cannot get the lock | Another update is running. Wait a minute and try again. |
| Task 6 page does not load | Wait 3 minutes after the instance shows Running, because the script is still installing. Check that HTTP is allowed in the security group, use http not https, then read /var/log/cloud-init-output.log over SSH. |
| I locked myself out with the firewall | Path A: use the VM window itself (not SSH) to log in and run sudo ufw allow OpenSSH. Path B: use EC2 Instance Connect from the console. |

# Appendix A: How to Create a Free AWS Account

AWS offers new customers a Free Tier. As of December 2026, AWS says new customers can explore AWS at no cost for up to 6 months with up to $200 in credits: $100 when you sign up and up to $100 more as you explore foundational services. The Free plan and credits are available only to new AWS customers; if you have or ever had an AWS account you may not qualify. Offers change, so confirm the current terms on the AWS Free Tier page before you sign up.

## A.1 Before You Start

- A Google, GitHub, Apple or Amazon login, or an email address you can open.
- A phone number and your contact address (AWS assigns your project's Region from the country in your contact address).
- A debit or credit card may be requested for verification. AWS says most new customers are not required to provide a payment method; when one is requested, AWS holds USD $1 (or the equivalent) for 3 to 5 days to verify you, and does not charge you while you stay on the Free plan.
## A.2 Step by Step

Step 1: Open the sign-up page. Go to aws.amazon.com/free, then choose Create an AWS Account. You can also open the sign-up page directly at signin.aws.amazon.com/signup.

Step 2: Choose how to sign up. Enter your email or choose a login such as Google, GitHub, Apple or Amazon. If you choose one, you are sent to that provider to sign in and then returned to AWS.

Step 3: Enter your name. Type your name and choose Continue. This name is shown to teammates if you later share a project.

Step 4: Verify your email. Enter the verification code sent to your email and choose Continue.

Step 5: Create a password. Use 8 to 128 characters with at least three of these types: uppercase, lowercase, numbers and symbols. It must not match your name or email. Choose Continue.

Step 6: Enter contact details. Fill in your contact information and choose Continue. If AWS asks for a payment method or extra verification, follow the screen.

Step 7: Open the console. AWS creates your first project in one of its supported Regions and opens the AWS Management Console. To reach account settings, choose Manage projects in the console.

## A.3 Do These Three Things on Day One

| Action | Why it matters |
|---|---|
| Turn on multi-factor authentication (MFA) | Protects your account if your password leaks. Open AWS Settings and register an authenticator app. |
| Check the Free plan status and your credits | You should see your remaining credits and expiry. Stay on the Free plan unless you understand the costs of upgrading. |
| Create a budget alert | AWS Budgets can email you before spending becomes a surprise. If you ever upgrade to a Paid plan, also create a spend limit in AWS Settings. |

## A.4 Stay Safe and Keep Your Credits

- Terminate EC2 instances and delete extra volumes when you finish a lab.
- Never commit .pem files, passwords or access keys to GitHub or share them in chats.
- Use only the services you need. The new sign-up includes the services used in this lab, including EC2, VPC networking, S3 and CloudWatch.
- If you cannot create an account, use Path A. The skills are the same.
Screens and options change often. If a screen looks different from this guide, follow the on-screen instructions and the official AWS documentation on creating an account.

# Appendix B: Reference deploy.sh

Compare your AI-written script with this reference. Run it as ./deploy.sh YourName.

```
#!/usr/bin/env bash
# deploy.sh - one-command web server setup for Ubuntu Server
set -euo pipefail
 
NAME="${1:-Student}"
 
echo "Updating the package list..."
sudo apt-get update -y
 
echo "Installing nginx and ufw..."
sudo apt-get install -y nginx ufw
 
echo "Configuring the firewall (SSH first!)..."
sudo ufw allow OpenSSH
sudo ufw allow 'Nginx HTTP'
sudo ufw --force enable
 
echo "Writing the web page..."
sudo tee /var/www/html/index.html > /dev/null <<HTML
<!DOCTYPE html>
<html>
<head><title>My Cloud Server</title></head>
<body style="font-family:Arial;text-align:center;margin-top:80px">
<h1>Deployed by a script!</h1>
<p>${NAME} | BS CADO, Semester I</p>
</body>
</html>
HTML
 
echo "Starting nginx..."
sudo systemctl enable --now nginx
 
echo "Done. Open the page in your browser."
```

# Appendix C: Mentor Run-Sheet (For Iqbal Uddin Khan)

A quick control sheet for the 75-minute session. Slide numbers refer to the companion deck, BS_CADO_Cloud_Lab_Deck_V4.pptx.

| Clock | Slides | Action | Check |
|---|---|---|---|
| 0:00-0:03 | 1-2 | Welcome and agenda | Projector and terminal font ready |
| 0:03-0:08 | 3-7 | Your introduction, journey, GitHub and LinkedIn | Add your own story |
| 0:08-0:15 | 8-10 | The big idea, the evidence and equal futures | Read the sources aloud |
| 0:15-0:18 | 11-12 | Why the BS CADO degree matters and what graduates can build and run | Link to your own program vision |
| 0:18-0:21 | 13-14 | Lab overview and choose your path | Count VM versus AWS students |
| 0:21-0:31 | 15 | Task 1 | Help students stuck on SSH |
| 0:31-0:39 | 16 | Task 2 | Celebrate the first live page |
| 0:39-0:47 | 17 | Task 3 | Warn: allow SSH before enabling the firewall |
| 0:47-0:57 | 18 | Task 4 | Docker group requires re-login |
| 0:57-1:05 | 19 | Task 5 | Insist on the safety checklist |
| 1:05-1:12 | 20-24 | Recap, AWS Free Tier, hygiene, roadmap, 30-day challenge | Send the guide link |
| 1:12-1:15 | 25 | Closing and questions | Collect the five screenshots |

Before the session: run all five tasks yourself on both paths, and Task 6 on AWS. Keep a recorded backup of each task. Ask students to finish Task 0 in advance, because the Ubuntu download is about 3 GB and campus bandwidth is limited.

