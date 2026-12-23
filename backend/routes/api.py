from flask import Blueprint, request, jsonify

from ml.preprocessing import preprocess_text

import mysql.connector
from config import DB_CONFIG

import os
import joblib
import pandas as pd


api = Blueprint("api", __name__)


# ==========================================================
# File paths
# ==========================================================

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

MODEL_PATH = os.path.join(
    BASE_DIR,
    "ml",
    "svm_model.pkl"
)

VECTORIZER_PATH = os.path.join(
    BASE_DIR,
    "ml",
    "tfidf_vectorizer.pkl"
)

IPC_DATASET_PATH = os.path.join(
    BASE_DIR,
    "..",
    "mlmodel",
    "data",
    "processed",
    "ipc_cleaned.csv"
)


# ==========================================================
# Load ML components
# ==========================================================

print("Loading ML model...")

model = joblib.load(MODEL_PATH)

print("Loading TF-IDF vectorizer...")

vectorizer = joblib.load(VECTORIZER_PATH)

print("ML files loaded successfully!")


# ==========================================================
# Load IPC legal dataset
# ==========================================================

print("Loading IPC legal dataset...")

ipc_data = pd.read_csv(IPC_DATASET_PATH)

print("IPC legal dataset loaded:", len(ipc_data), "rows")


# ==========================================================
# Database Connection
# ==========================================================

def get_db_connection():
    return mysql.connector.connect(**DB_CONFIG)


# ==========================================================
# Health Check
# ==========================================================

@api.route("/", methods=["GET"])
def home():

    return jsonify({
        "status": "running",
        "message": "IPC Prediction Backend is running successfully!"
    })


# ==========================================================
# Predict IPC
# ==========================================================

@api.route("/predict", methods=["POST"])
def predict():

    try:

        # --------------------------------------------------
        # Get JSON data
        # --------------------------------------------------

        data = request.get_json()

        if not data:

            return jsonify({
                "success": False,
                "message": "Request body is empty."
            }), 400


        # --------------------------------------------------
        # Get complaint
        # --------------------------------------------------

        complaint = data.get("complaint")

        if not complaint:

            return jsonify({
                "success": False,
                "message": "Complaint is required."
            }), 400


        # --------------------------------------------------
        # Preprocessing
        # --------------------------------------------------

        clean_text = preprocess_text(complaint)


        # --------------------------------------------------
        # TF-IDF
        # --------------------------------------------------

        X = vectorizer.transform([clean_text])


        # --------------------------------------------------
        # ML Prediction
        # --------------------------------------------------

        prediction = model.predict(X)[0]


        # --------------------------------------------------
        # IPC Legal Details
        # --------------------------------------------------

        ipc_number = str(prediction).replace("IPC_", "")

        section_key = f"section-{ipc_number}"


        ipc_row = ipc_data[
            ipc_data["IPC Section"]
            .astype(str)
            .str.strip()
            .str.lower()
            == section_key.lower()
        ]


        if not ipc_row.empty:

            ipc_details = ipc_row.iloc[0]

            offense = ipc_details["Offense"]
            punishment = ipc_details["Punishment"]
            cognizable = ipc_details["Cognizable"]
            bailable = ipc_details["Bailable"]
            court = ipc_details["Court"]

        else:

            offense = None
            punishment = None
            cognizable = None
            bailable = None
            court = None


        # --------------------------------------------------
        # Confidence
        # --------------------------------------------------

        probabilities = model.predict_proba(X)[0]

        confidence = max(probabilities) * 100

        confidence = round(float(confidence), 2)


        # ==================================================
        # Save prediction to database
        # ==================================================

        database_saved = False

        try:

            connection = get_db_connection()

            cursor = connection.cursor()

            query = """
                INSERT INTO predictions
                (complaint, processed_complaint, predicted_ipc, confidence)
                VALUES (%s, %s, %s, %s)
            """

            cursor.execute(
                query,
                (
                    complaint,
                    clean_text,
                    str(prediction),
                    confidence
                )
            )

            connection.commit()

            cursor.close()
            connection.close()

            database_saved = True

        except Exception as db_error:

            print("Database save failed:", db_error)


        # ==================================================
        # Return Response
        # ==================================================

        return jsonify({

            "success": True,

            "message": "Prediction generated successfully.",

            "data": {

                "complaint": complaint,

                "processed_complaint": clean_text,

                "predicted_ipc": str(prediction),

                "confidence": confidence,

                "ipc_section": section_key,

                "offense":
                    str(offense)
                    if offense is not None
                    else None,

                "punishment":
                    str(punishment)
                    if punishment is not None
                    else None,

                "cognizable":
                    str(cognizable)
                    if cognizable is not None
                    else None,

                "bailable":
                    str(bailable)
                    if bailable is not None
                    else None,

                "court":
                    str(court)
                    if court is not None
                    else None,

                "database_saved": database_saved
            }
        })


    # ======================================================
    # Error Handling
    # ======================================================

    except Exception as e:

        return jsonify({

            "success": False,

            "message": "Prediction failed.",

            "error": str(e)

        }), 500


# ==========================================================
# Prediction History
# ==========================================================

@api.route("/history", methods=["GET"])
def history():

    try:

        connection = get_db_connection()

        cursor = connection.cursor(dictionary=True)

        query = """
            SELECT
                id,
                complaint,
                processed_complaint,
                predicted_ipc,
                confidence,
                created_at
            FROM predictions
            ORDER BY id DESC
        """

        cursor.execute(query)

        predictions = cursor.fetchall()

        cursor.close()
        connection.close()

        return jsonify({

            "success": True,

            "message": "Prediction history fetched successfully.",

            "data": predictions

        })

    except Exception as e:

        return jsonify({

            "success": False,

            "message": "Failed to fetch prediction history.",

            "error": str(e)

        }), 500


# ==========================================================
# Analytics
# ==========================================================

@api.route("/analytics", methods=["GET"])
def analytics():

    try:

        connection = get_db_connection()

        cursor = connection.cursor(dictionary=True)

        query = """
            SELECT
                COUNT(*) AS total_predictions,
                AVG(confidence) AS average_confidence
            FROM predictions
        """

        cursor.execute(query)

        stats = cursor.fetchone()


        # --------------------------------------------------
        # Find most predicted IPC
        # --------------------------------------------------

        query = """
            SELECT
                predicted_ipc,
                COUNT(*) AS prediction_count
            FROM predictions
            GROUP BY predicted_ipc
            ORDER BY prediction_count DESC
            LIMIT 1
        """

        cursor.execute(query)

        most_predicted = cursor.fetchone()


        cursor.close()
        connection.close()


        return jsonify({

            "success": True,

            "message": "Analytics fetched successfully.",

            "data": {

                "total_predictions":
                    stats["total_predictions"],

                "most_predicted_ipc":
                    most_predicted["predicted_ipc"]
                    if most_predicted
                    else None,

                "average_confidence":
                    round(
                        float(stats["average_confidence"]),
                        2
                    )
                    if stats["average_confidence"] is not None
                    else 0

            }

        })


    except Exception as e:

        return jsonify({

            "success": False,

            "message": "Failed to fetch analytics.",

            "error": str(e)

        }), 500


# ==========================================================
# IPC Details
# ==========================================================

@api.route("/ipc/<section>", methods=["GET"])
def ipc_details(section):

    return jsonify({

        "success": True,

        "message": "IPC details endpoint is working.",

        "data": {

            "ipc_number": section

        }

    })


# ==========================================================
# Feedback
# ==========================================================

@api.route("/feedback", methods=["POST"])
def feedback():

    try:

        data = request.get_json() or {}

        complaint = (data.get("complaint") or "").strip()
        correct_ipc = (data.get("correct_ipc") or "").strip()

        if not complaint or not correct_ipc:
            return jsonify({
                "success": False,
                "message": "Complaint and correct IPC are required."
            }), 400

        prediction_id = data.get("prediction_id")
        prediction_id = int(prediction_id) if str(prediction_id or "").isdigit() else None

        connection = get_db_connection()
        cursor = connection.cursor()

        cursor.execute(
            """
            INSERT INTO feedback
            (prediction_id, complaint, predicted_ipc, correct_ipc, comment)
            VALUES (%s, %s, %s, %s, %s)
            """,
            (
                prediction_id,
                complaint,
                (data.get("predicted_ipc") or "").strip(),
                correct_ipc,
                (data.get("comment") or "").strip()
            )
        )

        connection.commit()
        cursor.close()
        connection.close()

        return jsonify({
            "success": True,
            "message": "Feedback saved successfully."
        })

    except Exception as e:

        return jsonify({
            "success": False,
            "message": "Failed to save feedback.",
            "error": str(e)
        }), 500