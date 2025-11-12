document.addEventListener("DOMContentLoaded", function() {
    const button = document.getElementById("thankButton");
    const message = document.getElementById("message");

    if (button) {
        button.addEventListener("click", function() {
            message.textContent = "Thank you for contacting me!";
        });
    }
});