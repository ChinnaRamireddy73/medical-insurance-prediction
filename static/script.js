document.addEventListener('DOMContentLoaded', () => {
    const form = document.getElementById('predictionForm');
    const predictBtn = document.getElementById('predictBtn');
    const spinner = predictBtn.querySelector('.spinner');
    const btnText = predictBtn.querySelector('.btn-text');
    const resultCard = document.getElementById('result-card');
    const costValue = document.getElementById('cost-value');
    const errorMessage = document.getElementById('error-message');
    const resetBtn = document.getElementById('resetBtn');

    form.addEventListener('submit', async (e) => {
        e.preventDefault();
        
        // UI Loading State
        setLoading(true);
        errorMessage.classList.add('hidden');
        resultCard.classList.add('hidden');

        // Gather Data
        const formData = {
            age: document.getElementById('age').value,
            sex: document.getElementById('sex').value,
            bmi: document.getElementById('bmi').value,
            children: document.getElementById('children').value,
            smoker: document.getElementById('smoker').value,
            region: document.getElementById('region').value
        };

        try {
            const response = await fetch('/predict', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify(formData)
            });

            const data = await response.json();

            if (!response.ok) {
                throw new Error(data.error || 'Failed to get prediction');
            }

            // Display Result
            costValue.textContent = formatCurrency(data.predicted_cost);
            resultCard.classList.remove('hidden');
            
            // Scroll to result on mobile
            if (window.innerWidth < 600) {
                resultCard.scrollIntoView({ behavior: 'smooth' });
            }

        } catch (error) {
            console.error('Error:', error);
            errorMessage.textContent = error.message;
            errorMessage.classList.remove('hidden');
        } finally {
            setLoading(false);
        }
    });

    resetBtn.addEventListener('click', () => {
        form.reset();
        resultCard.classList.add('hidden');
        errorMessage.classList.add('hidden');
        window.scrollTo({ top: 0, behavior: 'smooth' });
    });

    function setLoading(isLoading) {
        if (isLoading) {
            predictBtn.disabled = true;
            spinner.classList.remove('hidden');
            btnText.textContent = 'Calculating...';
        } else {
            predictBtn.disabled = false;
            spinner.classList.add('hidden');
            btnText.textContent = 'Predict Cost';
        }
    }

    function formatCurrency(value) {
        return new Intl.NumberFormat('en-US', {
            style: 'decimal',
            minimumFractionDigits: 2,
            maximumFractionDigits: 2
        }).format(value);
    }
});
