from flask import Flask, request, jsonify
from flask_cors import CORS
import myglobal
from myglobal import logger
import player
import threading


"""
usage:
curl -X POST -H "Content-Type: application/json" \
  -d '{"action":"play","file":"routine-1.csv"}' \
  http://localhost:5002/command
"""


play_thread = None
play_lock = threading.Lock()

app = Flask(__name__)
# to manage cross origin serving on browser (the HTTP OPTION need to be served)
CORS(app)

@app.route('/command', methods=['POST'])
def handle_command():
    """
    Handle PLAYER API commands and forward them to Arduino.
    
    Expected JSON payload:
    {

    }
    """
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({"status": "error", "message": "No JSON payload"}), 400
        
        action = data.get("action")
        
        if action == "play":
            f = data.get("file")
                        
            global play_thread
            with play_lock:
                if play_thread and play_thread.is_alive():
                    return jsonify({"status": "error", "message": "Already playing"}), 401
             
                logger.info(f"PLAYER API: play file in a separated thread: {f}")
                choral = player.Choral()
                choral.setup_from_csv(myglobal.partition_folder() / "csvs" / f)
                play_thread = threading.Thread(target=choral.play, daemon=True)
                play_thread.start()
                
            return jsonify({
                "status": "play started"
            }), 200
            
        else:
            return jsonify({
                "status": "error",
                "message": f"Unknown action: {action}"
            }), 400
            
    except Exception as e:
        logger.error(f"PLAYER API error: {e}")
        return jsonify({"status": "error", "message": str(e)}), 500



def run_api(host='0.0.0.0', port=5002, debug=False):
    """Run the Flask PLAYER API server in a separate thread."""    
    logger.info(f"Starting Arduino PLAYER API on {host}:{port}")
    app.run(host=host, port=port, debug=debug, threaded=True)


if __name__ == "__main__":
    # setup can be commented out if we want to fake the command 
    run_api(port=5002, debug=True)
  