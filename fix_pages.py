import os
import glob

base_dir = "v:/AURA/frontend/src/app"
for file in glob.glob(f"{base_dir}/**/page.tsx", recursive=True):
    with open(file, "r", encoding="utf-8") as f:
        content = f.read()
    
    if "initial={ opacity: 0" in content:
        content = content.replace("initial={ opacity: 0, y: -20 }", "initial={{ opacity: 0, y: -20 }}")
        content = content.replace("animate={ opacity: 1, y: 0 }", "animate={{ opacity: 1, y: 0 }}")
        content = content.replace("initial={ opacity: 0 }", "initial={{ opacity: 0 }}")
        content = content.replace("animate={ opacity: 1 }", "animate={{ opacity: 1 }}")
        content = content.replace("transition={ delay: 0.1 }", "transition={{ delay: 0.1 }}")
        content = content.replace("initial={ opacity: 0, scale: 0.95 }", "initial={{ opacity: 0, scale: 0.95 }}")
        content = content.replace("animate={ opacity: 1, scale: 1 }", "animate={{ opacity: 1, scale: 1 }}")
        content = content.replace("transition={ delay: 0.2 }", "transition={{ delay: 0.2 }}")
        
        with open(file, "w", encoding="utf-8") as f:
            f.write(content)
        print(f"Fixed {file}")
