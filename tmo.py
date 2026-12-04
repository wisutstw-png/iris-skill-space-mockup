import subprocess,sys,os,signal
# run a command with a time limit and stop its whole process group on timeout
p=subprocess.Popen(sys.argv[2:],start_new_session=True)
try: sys.exit(p.wait(int(sys.argv[1])))
except subprocess.TimeoutExpired: os.killpg(p.pid,signal.SIGTERM); p.wait(); sys.exit(124)
