from flask import Flask, jsonify
import subprocess

app = Flask(__name__)

@app.route("/services/nvidia-smi/", methods=["GET"])
def nvidia_smi():
    try:
        output = subprocess.check_output([
            "nvidia-smi",
            "--query-gpu=index,name,temperature.gpu,power.draw,memory.used,memory.total,utilization.gpu",
            "--format=csv,noheader,nounits"
        ], encoding="utf-8")

        gpus = []
        for line in output.strip().split("\n"):
            idx, name, temp, power, mem_used, mem_total, util = [x.strip() for x in line.split(",")]
            gpus.append({
                "id": idx,
                "name": name,
                "temperature": int(temp),
                "power": f"{power} W",
                "memory_used": int(mem_used),
                "memory_total": int(mem_total),
                "utilization": int(util)
            })

        return jsonify({"gpus": gpus})
    except Exception as e:
        return jsonify({"error": str(e)})

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8888)
