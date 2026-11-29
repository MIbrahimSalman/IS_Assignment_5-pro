# Bringing the lab up in a Claude Code cloud sandbox

On a normal machine with Docker Desktop just follow the task. The cloud sandbox needed
these extra steps (none of them change files under `siem-lab/`):

1. **Start Docker daemon** (not running by default; we are root):
   `nohup dockerd > <scratchpad>/dockerd.log 2>&1 &`
2. **Docker Hub rate limit (429):** use Google's mirror —
   `/etc/docker/daemon.json` = `{"registry-mirrors":["https://mirror.gcr.io"]}`, restart dockerd,
   and `docker pull mirror.gcr.io/<image>` then `docker tag` to the original names
   (`node:24-slim`, `ubuntu:24.04`, `wazuh/wazuh-manager:4.14.10`, `bkimminich/juice-shop:v20.4.0`).
3. **TLS proxy CA:** builds that download over HTTPS fail with "self-signed certificate".
   Rebuild local copies of the three base images with `/root/.ccr/ca-bundle.crt` added
   (Debian/Ubuntu: copy into `/usr/local/share/ca-certificates/`; the manager is Amazon Linux:
   `/etc/pki/ca-trust/source/anchors/` + `update-ca-trust`). Then `docker compose build --pull=false`.
4. **No IPv6 in the sandbox kernel:** nginx in web-server fails on `listen [::]:80`.
   Inside the running container only:
   `sed -i 's|^\s*listen \[::\]:80 default_server;|    # disabled: no IPv6|' /etc/nginx/conf.d/default.conf && supervisorctl restart nginx`
5. Browser screenshots: Playwright is preinstalled; set `NO_PROXY='*'` so 127.0.0.20/21 are reached directly.
6. LaTeX: `apt-get install texlive-latex-base texlive-latex-recommended texlive-latex-extra texlive-pictures texlive-fonts-recommended lmodern`.

If containers were recreated, redo Task 2 edits inside them (they are not persisted in the repo;
the edited files are saved in `evidence/configs/` for reference).
