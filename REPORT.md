# Project Report: BS CADO Welcome Workshop

**Author:** Iqbal Uddin Khan, Assistant Professor and BS/AD Program Coordinator, Department of IT, Hamdard University Karachi
**Program:** BS Cloud Application Development and Operations (BS CADO), Semester I

## 1. Summary
"Cloud Is the Platform": a 75-minute welcome lab in which first-semester students launch a server, publish a page, secure it, run containers and review an AI-written deploy script. The message is that Cloud, Cyber and AI are equal futures built on one foundation. An optional mini-cloud demo goes further.

## 2. Contents
| Item | Role | Location |
|---|---|---|
| Deck V5 (40 slides, speaker notes) | Main presentation | `slides/` |
| Lab Guide V4 | Main student guide | `docs/LAB_GUIDE.md` |
| Mini-cloud (Docker, nginx, SeaweedFS, Prometheus, Grafana) | Optional demo | repository root |
| Earlier deck, lab guide and commands | Kept for reference | `archive/` |

## 3. Session plan
| Time | Part | Slides |
|---|---|---|
| 0:00-0:21 | Welcome, mentor, why Cloud, Cyber, AI and BS CADO, choose a path | 1-14 |
| 0:21-0:31 | Task 1: launch a server | 15 |
| 0:31-0:39 | Task 2: publish a web page | 16 |
| 0:39-0:47 | Task 3: firewall, SSH keys, logs | 17 |
| 0:47-0:57 | Task 4: containers | 18 |
| 0:57-1:05 | Task 5: AI-assisted automation | 19 |
| 1:05-1:15 | Recap, AWS Free Tier, hygiene, roadmap, closing | 20-25 |

Slides 26-40, "Under the Hood of Cloud Computing", are outside the 75-minute plan. They cover provider architecture, hypervisors, hardware, compute, storage, networking and scheduling.

## 4. Lab paths
- **Path A (recommended):** Ubuntu Server 26.04 LTS in VirtualBox on a laptop with 8 GB RAM.
- **Path B:** an AWS EC2 instance.
- **Bonus Task 6 (AWS):** `scripts/aws-webserver.sh` as EC2 user data builds a web server at first boot.

## 5. Optional mini-cloud demo
A bank finance API is containerized, load balanced, scaled, monitored and rebuilt. It needs Docker Desktop, Python 3.12 and about 16 GB RAM.
```powershell
cd C:\cado-cloud-lab
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install boto3
docker compose up -d --build --scale api=3
python tools\storage_demo.py
python tools\loadgen.py http://localhost:8080/summary 60 24
docker compose down
```
Addresses: 8080 (API), 3000 (Grafana), 9090 (Prometheus), 8333 (object storage). All data is synthetic.

## 6. Known issues and fixes
1. **Self-heal (guide Task 4, slide 18, mini-cloud demo).** Docker treats `docker kill` as a manual stop, so the restart policy does not restart the container. On the lab server, simulate a crash instead:
   ```bash
   sudo kill -9 $(docker inspect -f '{{.State.Pid}}' web1)
   sleep 3
   docker ps
   ```
   For the mini-cloud on Docker Desktop, try this and rehearse first:
   ```powershell
   $p = docker inspect -f '{{.State.Pid}}' cado-cloud-lab-api-1
   docker run --rm --privileged --pid=host alpine kill -9 $p
   ```
2. **Slide 18 command.** It has no `-v ~/site:/usr/share/nginx/html:ro`, so it shows the default nginx page, not the student's page. The guide's command is correct.
3. **Deck version.** The guide's run-sheet (Appendix C) names Deck V4; this repository has V5.
4. **Trial balance.** `storage_demo.py` changes one side only, so the "corrected" version does not balance.
5. **Mini-cloud security.** Storage credentials are in the code and Grafana gives anonymous users Admin rights. Use on a trusted laptop only.

## 7. Verification status
Shell scripts passed a syntax check, Python files compile, and the API summary and data generator were checked against the data. VirtualBox, Docker, AWS and the lab commands were **not** run. Figures and offers quoted in the deck and guide were not re-verified.
