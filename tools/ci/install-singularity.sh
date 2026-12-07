#!/bin/bash
set -ex -o pipefail
# Resolve the latest release by following the web redirect of releases/latest
# (to .../releases/tag/<tag>) instead of querying the GitHub API, whose
# anonymous rate limit is shared by all jobs on the runner's IP and was
# hit (HTTP 403).
url="$(curl -fsSLI --retry 3 -o /dev/null -w '%{url_effective}' https://github.com/sylabs/singularity/releases/latest)"
release="${url##*/}"
case "$release" in
  v[0-9]*) ;;
  *) echo "Could not determine the latest singularity release from $url" >&2; exit 1;;
esac
codename="$(lsb_release -cs)"
arch="$(dpkg --print-architecture)"
wget -O /tmp/singularity-ce.deb "https://github.com/sylabs/singularity/releases/download/$release/singularity-ce_${release#v}-${codename}_$arch.deb"
sudo DEBIAN_FRONTEND=noninteractive apt-get install -y uidmap libfuse2 fuse2fs
sudo dpkg -i /tmp/singularity-ce.deb
sudo DEBIAN_FRONTEND=noninteractive apt-get install -f
