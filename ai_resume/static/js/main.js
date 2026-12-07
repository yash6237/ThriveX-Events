document.addEventListener('DOMContentLoaded', () => {
    const form = document.getElementById('resumeForm');
    const inputs = form.querySelectorAll('input, textarea');

    // Live Preview Updates
    inputs.forEach(input => {
        input.addEventListener('input', () => {
            const id = input.id;
            updatePreview(id, input.value);
        });
    });

    function updatePreview(id, value) {
        if (!value) return;

        if (id === 'fullName') document.getElementById('prevName').textContent = value.toUpperCase();
        if (id === 'email' || id === 'phone' || id === 'location') {
            const email = document.getElementById('email').value;
            const phone = document.getElementById('phone').value;
            const location = document.getElementById('location').value;
            document.getElementById('prevContact').textContent = `${email} | ${phone} | ${location}`;
        }
        if (id === 'summary') document.getElementById('prevSummary').textContent = value;
        if (id === 'experience') document.getElementById('prevExperience').textContent = value;
        if (id === 'education') document.getElementById('prevEducation').textContent = value;
        if (id === 'skills') document.getElementById('prevSkills').textContent = value;
    }

    // Form Submission
    form.addEventListener('submit', async (e) => {
        e.preventDefault();

        const data = {
            fullName: document.getElementById('fullName').value,
            email: document.getElementById('email').value,
            phone: document.getElementById('phone').value,
            location: document.getElementById('location').value,
            targetJob: document.getElementById('targetJob').value,
            summary: document.getElementById('summary').value,
            experience: document.getElementById('experience').value,
            education: document.getElementById('education').value,
            skills: document.getElementById('skills').value
        };

        const submitBtn = e.target.querySelector('button');
        const originalText = submitBtn.innerHTML;
        submitBtn.disabled = true;
        submitBtn.innerHTML = '<span class="spinner-border spinner-border-sm me-2"></span>AI is polishing...';

        try {
            const response = await fetch('/generate-resume', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify(data),
            });

            const result = await response.json();

            if (result.status === 'success') {
                // Update preview with "enhanced" AI content if summary was empty
                if (!data.summary) {
                    document.getElementById('prevSummary').textContent = result.data.summary;
                }
                document.getElementById('actionButtons').classList.remove('d-none');
                alert('Success! Your resume has been enhanced and is ready for download.');
            }
        } catch (error) {
            console.error('Error:', error);
            alert('Something went wrong. Please try again.');
        } finally {
            submitBtn.disabled = false;
            submitBtn.innerHTML = originalText;
        }
    });
});
