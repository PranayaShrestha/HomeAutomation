function sendNotification() {
    // Check if the browser supports notifications
    if (!("Notification" in window)) {
        alert("This browser does not support system notifications");
    } else if (Notification.permission === "granted") {
        // If the permission is already granted, show the notification
        showNotification();
    } else if (Notification.permission !== 'denied') {
        // Request permission from the user
        Notification.requestPermission().then(function (permission) {
            // If the user accepts, show the notification
            if (permission === "granted") {
                showNotification();
            }
        });
    }
}

function showNotification() {
    var notification = new Notification("Notification Title", {
        body: "Notification Message",
        icon: "notification-icon.png" // You can specify the path to your notification icon here
    });

    // Optional: Close the notification after a few seconds
    setTimeout(function () {
        notification.close();
    }, 5000);
}


function changeImage() {
    var circularImage = document.getElementById("circular-image");
    var imageLabel = document.getElementById("image-label");

    if (circularImage.src.endsWith("1.png")) {
        circularImage.src = "3.png";
        imageLabel.innerText = "Water Tap Status";
    } else if (circularImage.src.endsWith("3.png")) {
        circularImage.src = "5.png";
        imageLabel.innerText = "Humidity";
    } else {
        circularImage.src = "1.png";
        imageLabel.innerText = "LPG Regulator Status";
    }
}

function showDropdown() {
    var dropdownContent = document.querySelector(".dropdown-content");
    dropdownContent.style.display = dropdownContent.style.display === "block" ? "none" : "block";
}
