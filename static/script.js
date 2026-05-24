// ==========================================
// PDF UPLOAD FUNCTION
// ==========================================

async function uploadPDF() {

    // Get PDF input element
    const pdfInput = document.getElementById("pdf-upload");

    // Get selected file
    const file = pdfInput.files[0];

    // Validate file
    if (!file) {

        alert("Please upload a PDF document first.");

        return;
    }

    // Create form data
    const formData = new FormData();

    formData.append("pdf", file);

    try {

        // Send PDF to Flask backend
        const response = await fetch("/upload", {

            method: "POST",

            body: formData
        });

        // Convert response to JSON
        const data = await response.json();

        // Display response
        alert(data.message);

    } catch (error) {

        console.error("Upload Error:", error);

        alert("Error uploading PDF.");
    }
}


// ==========================================
// SEND MESSAGE FUNCTION
// ==========================================

async function sendMessage() {

    // Get input field
    const inputField = document.getElementById("user-input");

    // Get user message
    const message = inputField.value.trim();


    // --------------------------------------
    // VALIDATE MESSAGE
    // --------------------------------------

    if (!message) {

        return;
    }


    // --------------------------------------
    // DISPLAY USER MESSAGE
    // --------------------------------------

    addMessage(message, "user");


    // --------------------------------------
    // CLEAR INPUT FIELD
    // --------------------------------------

    inputField.value = "";


    try {

        // ----------------------------------
        // SEND REQUEST TO BACKEND
        // ----------------------------------

        const response = await fetch("/chat", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                message: message
            })
        });


        // ----------------------------------
        // CONVERT RESPONSE TO JSON
        // ----------------------------------

        const data = await response.json();


        // ----------------------------------
        // DISPLAY BOT RESPONSE
        // ----------------------------------

        addMessage(data.response, "bot");


    } catch (error) {

        console.error("Chat Error:", error);

        addMessage("Error communicating with server.", "bot");
    }
}


// ==========================================
// FUNCTION TO DISPLAY CHAT MESSAGES
// ==========================================

function addMessage(message, sender) {

    // Get chat container
    const chatBox = document.getElementById("chat-box");


    // Create message div
    const messageDiv = document.createElement("div");


    // Assign CSS class
    messageDiv.className = sender;


    // Insert message text
    messageDiv.innerText = message;


    // Add message to chat box
    chatBox.appendChild(messageDiv);


    // Auto-scroll to latest message
    chatBox.scrollTop = chatBox.scrollHeight;
}