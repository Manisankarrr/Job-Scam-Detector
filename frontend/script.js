document.addEventListener('DOMContentLoaded', () => {
    const jobText = document.getElementById('jobText');
    const checkBtn = document.getElementById('checkBtn');
    const resultArea = document.querySelector('.result-area');
    const resultIcon = document.getElementById('resultIcon');
    const resultText = document.getElementById('resultText');
    const confidence = document.getElementById('confidence');
    const keywords = document.getElementById('keywords');
    const loader = document.getElementById('loader');

    const feedbackYes = document.getElementById('feedbackYes');
    const feedbackNo = document.getElementById('feedbackNo');
    const feedbackMsg = document.getElementById('feedbackMessage');

    let currentPrediction = null;

    checkBtn.addEventListener('click', async () => {
        const text = jobText.value.trim();

        if (!text) {
            alert('Please enter a job description');
            return;
        }

        // Reset feedback
        feedbackMsg.classList.add('hidden');
        feedbackMsg.textContent = '';
        currentPrediction = text;

        // Show loader
        loader.classList.remove('hidden');
        resultArea.classList.add('hidden');

        try {
            const response = await fetch('http://localhost:5000/predict', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ text })
            });

            const data = await response.json();
            displayResult(data);
        } catch (error) {
            console.error('Error:', error);
            alert('Error analyzing job. Please try again.');
        } finally {
            loader.classList.add('hidden');
            resultArea.classList.remove('hidden');
        }
    });

    function displayResult(data) {
        const isScam = data.label === 'scam';

        // Icon & Message
        resultIcon.innerHTML = isScam ? '⚠️' : '✅';
        resultText.textContent = isScam ? '⚠️ Scam Suspected' : '✅ Legit Job';
        resultText.className = isScam ? 'scam' : 'legit';

        // Confidence
        confidence.textContent = `Confidence: ${data.confidence}%`;

        // Keywords
        keywords.innerHTML = '';
        if (data.keywords && data.keywords.length > 0) {
            const title = document.createElement('p');
            title.textContent = 'Key indicators:';
            keywords.appendChild(title);

            data.keywords.forEach(k => {
                const span = document.createElement('span');
                span.className = 'keyword';
                span.textContent = k;
                keywords.appendChild(span);
            });
        }
    }

    // Feedback logic
    feedbackYes.addEventListener('click', () => {
        saveFeedback(currentPrediction, true);
        showFeedbackMsg("✅ Thanks for confirming!");
    });

    feedbackNo.addEventListener('click', () => {
        saveFeedback(currentPrediction, false);
        showFeedbackMsg("❗ Thanks! We'll use this to improve.");
    });

    function saveFeedback(text, isCorrect) {
        const feedback = {
            text,
            correct: isCorrect,
            timestamp: new Date().toISOString()
        };

        // Save to localStorage (later can be sent to backend/db)
        const logs = JSON.parse(localStorage.getItem('feedbackLogs') || '[]');
        logs.push(feedback);
        localStorage.setItem('feedbackLogs', JSON.stringify(logs));
    }

    function showFeedbackMsg(message) {
        feedbackMsg.textContent = message;
        feedbackMsg.classList.remove('hidden');
    }
});
