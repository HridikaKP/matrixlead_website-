console.log("MatrixLead Website Loaded");

// Smooth scrolling
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function (e) {
        e.preventDefault();
        document.querySelector(this.getAttribute('href')).scrollIntoView({
            behavior: 'smooth'
        });
    });
});

// Handle Form Submission
const leadForm = document.getElementById('leadForm');
if (leadForm) {
    leadForm.addEventListener('submit', async function (e) {
        e.preventDefault();

        const formData = new FormData(leadForm);
        const data = Object.fromEntries(formData.entries());

        const submitBtn = leadForm.querySelector('.submit-btn');
        const originalBtnText = submitBtn.innerText;
        submitBtn.innerText = "SENDING...";
        submitBtn.disabled = true;

        try {
            // 1. Save to Local Database
            const dbResponse = await fetch('/submit-lead', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify(data)
            });

            // 2. Send to Formspree
            // Replace 'YOUR_FORMSPREE_ID' with your actual Formspree ID
            const formspreeId = 'YOUR_FORMSPREE_ID';
            const formspreeResponse = await fetch(`https://formspree.io/f/${formspreeId}`, {
                method: 'POST',
                headers: {
                    'Accept': 'application/json'
                },
                body: formData // FormData works directly with Formspree
            });

            if (dbResponse.ok && formspreeResponse.ok) {
                alert("Thank you! Your message has been sent to our team and saved to the database.");
                leadForm.reset();
            } else if (!dbResponse.ok) {
                const result = await dbResponse.json();
                alert("Database Error: " + (result.error || "Something went wrong"));
            } else {
                alert("Formspree Error: Could not send email notification. Please check your Formspree ID.");
            }
        } catch (error) {
            console.error('Error:', error);
            alert("Failed to send message. Please try again later.");
        } finally {
            submitBtn.innerText = originalBtnText;
            submitBtn.disabled = false;
        }
    });
}
