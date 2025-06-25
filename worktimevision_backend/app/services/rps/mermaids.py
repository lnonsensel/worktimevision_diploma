import subprocess
import os

def render_mermaid_to_image(mermaid_code: str, output_path: str = "gantt.png"):
    """Рендерит Mermaid-код локально через mmdc (mermaid-cli)"""
    temp_mmd = "temp_gantt.mmd"
    with open(temp_mmd, "w") as f:
        f.write(mermaid_code)
    
    try:
        subprocess.run(
            ["mmdc", "--puppeteerConfigFile", "/app/puppeteer-config.json", "-i", temp_mmd, "-o", output_path],
            check=True,
            capture_output=True
        )
        return output_path
    except subprocess.CalledProcessError as e:
        raise Exception(f"Ошибка mmdc: {e.stderr.decode()}")
    finally:
        if os.path.exists(temp_mmd):
            os.remove(temp_mmd)