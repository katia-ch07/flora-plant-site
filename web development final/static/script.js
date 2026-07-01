//(developer.mozilla.org, 2023)

// Wait until the webpage is completely loaded before running code
document.addEventListener('DOMContentLoaded', function() {
    
    // Find all the pop-up alert banners on the page
    const alerts = document.querySelectorAll('.alert');
    alerts.forEach(function(alert) { // Loop through each alert banner
        setTimeout(function() { // Wait 4 seconds before running the fade out
            // Hide the banner using Bootstrap fade class
            alert.classList.remove('show');
            // Wait a tiny bit for animation, then delete it from the page
            setTimeout(function() {
                alert.remove();
            }, 150);
        }, 4000);
    });

    // Find all the plant cards on the page
    const cards = document.querySelectorAll('.custom-card');

    // Loop through each plant card to add hover actions
    cards.forEach(function(card) { // Make the hover animation movement look smooth
        card.style.transition = 'transform 0.2s ease-in-out, box-shadow 0.2s ease-in-out';
        // Lift the card and add a shadow when mouse moves over it
        card.addEventListener('mouseenter', function() {
            card.style.transform = 'translateY(-4px)';
            card.style.boxShadow = '0 12px 24px rgba(0,0,0,0.05)';
        });
        // Put the card back to normal when mouse leaves it
        card.addEventListener('mouseleave', function() {
            card.style.transform = 'translateY(0)';
            card.style.boxShadow = 'none';
        });
    });
});