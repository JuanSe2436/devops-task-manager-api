#!/bin/bash
set -e

# Grant Jenkins access to the Docker socket mounted from the host.
chmod 666 /var/run/docker.sock 2>/dev/null || true

# Drop privileges and continue with the default Jenkins startup.
exec gosu jenkins /usr/bin/tini -- /usr/local/bin/jenkins.sh "$@"
