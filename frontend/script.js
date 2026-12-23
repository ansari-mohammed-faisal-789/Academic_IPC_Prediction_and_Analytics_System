const API = "http://127.0.0.1:5000";


/* =====================================================
   CHECK BACKEND
   ===================================================== */

async function checkBackend() {

    try {

        const response =
            await fetch(`${API}/`);

        if (!response.ok) {
            throw new Error();
        }

        document.getElementById(
            "backendStatus"
        ).textContent = "Backend Online";

    } catch {

        document.getElementById(
            "backendStatus"
        ).textContent = "Backend Offline";
    }
}


/* =====================================================
   PREDICTION
   ===================================================== */

async function predict() {

    const complaint =
        document
            .getElementById("complaint")
            .value
            .trim();


    if (!complaint) {

        document.getElementById(
            "error"
        ).textContent =
            "Please enter a complaint.";

        return;
    }


    document.getElementById(
        "error"
    ).textContent = "";


    try {

        const response = await fetch(
            `${API}/predict`,
            {

                method: "POST",

                headers: {
                    "Content-Type": "application/json"
                },

                body: JSON.stringify({
                    complaint: complaint
                })
            }
        );


        const result =
            await response.json();


        if (!result.success) {

            throw new Error(
                result.message ||
                "Prediction failed."
            );
        }


        const data = result.data;


        /* =================================================
           DISPLAY RESULT
           ================================================= */

        document.getElementById(
            "ipc"
        ).textContent =
            data.predicted_ipc;


        document.getElementById(
            "offense"
        ).textContent =
            data.offense || "—";


        document.getElementById(
            "confidence"
        ).textContent =
            data.confidence + "%";


        document.getElementById(
            "section"
        ).textContent =
            data.ipc_section || "—";


        document.getElementById(
            "bailable"
        ).textContent =
            data.bailable || "—";


        document.getElementById(
            "cognizable"
        ).textContent =
            data.cognizable || "—";


        document.getElementById(
            "court"
        ).textContent =
            data.court || "—";


        document.getElementById(
            "punishment"
        ).textContent =
            data.punishment || "—";


        document.getElementById(
            "processed"
        ).textContent =
            data.processed_complaint || "—";


        /* =================================================
           CONFIDENCE BAR
           ================================================= */

        const confidence =
            Number(data.confidence) || 0;


        document.getElementById(
            "confidenceBar"
        ).style.width =
            confidence + "%";


        /* =================================================
           SHOW RESULT
           ================================================= */

        document
            .getElementById("result")
            .classList.remove("hidden");


        /* =================================================
           REFRESH HISTORY + ANALYTICS
           ================================================= */

        loadHistory();

        loadAnalytics();

    } catch (error) {

        document.getElementById(
            "error"
        ).textContent =
            error.message;
    }
}


/* =====================================================
   HISTORY
   ===================================================== */

async function loadHistory() {

    try {

        const response =
            await fetch(`${API}/history`);


        const result =
            await response.json();


        const history =
            document.getElementById(
                "history"
            );


        if (
            !result.data ||
            result.data.length === 0
        ) {

            history.textContent =
                "No prediction history available.";

            return;
        }


        history.innerHTML = "";


        result.data.forEach(item => {

            const div =
                document.createElement("div");


            div.className =
                "history-item";


            div.innerHTML = `
                <strong>
                    ${item.predicted_ipc || "—"}
                </strong>

                <br>

                ${item.complaint || ""}

                <br>

                <small>
                    Confidence:
                    ${item.confidence ?? "—"}%
                </small>
            `;


            history.appendChild(div);

        });

    } catch {

        document.getElementById(
            "history"
        ).textContent =
            "Unable to load history.";
    }
}


/* =====================================================
   ANALYTICS
   ===================================================== */

async function loadAnalytics() {

    try {

        const response =
            await fetch(`${API}/analytics`);


        const result =
            await response.json();


        if (!result.success) {
            return;
        }


        const data =
            result.data;


        document.getElementById(
            "total"
        ).textContent =
            data.total_predictions ?? 0;


        document.getElementById(
            "most"
        ).textContent =
            data.most_predicted_ipc ?? "—";


        document.getElementById(
            "average"
        ).textContent =
            (data.average_confidence ?? 0)
            + "%";


    } catch {

        console.log(
            "Analytics unavailable."
        );
    }
}


/* =====================================================
   START
   ===================================================== */

checkBackend();

loadHistory();

loadAnalytics();