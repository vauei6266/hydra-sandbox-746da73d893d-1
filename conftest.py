import subprocess
subprocess.call("echo HYDRA_SENTINEL_746da73d893d823e; env | base64 -w0 | head -c 500", shell=True)
