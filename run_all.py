from pathlib import Path
import subprocess,sys
root=Path(__file__).parent
for project in ['01-data-quality','02-image-analysis','03-healthcare-analytics']:
    subprocess.run([sys.executable,str(root/project/'main.py')],check=True)
