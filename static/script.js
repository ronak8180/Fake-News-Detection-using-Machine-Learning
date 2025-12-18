document.addEventListener('DOMContentLoaded', () => {
    const newsInput = document.getElementById('newsInput');
    const analyzeBtn = document.getElementById('analyzeBtn');
    const clearBtn = document.getElementById('clearBtn');
    const resultSection = document.getElementById('resultSection');
    const resultText = document.getElementById('resultText');
    const resultDesc = document.getElementById('resultDesc');
    const resultIcon = document.getElementById('resultIcon');
    const closeResult = document.querySelector('.close-result');
    const charCount = document.getElementById('charCount');
    const btnText = document.querySelector('.btn-text');
    const loader = document.querySelector('.loader');

    // Char count update
    newsInput.addEventListener('input', () => {
        charCount.innerText = `${newsInput.value.length} characters`;
    });

    // Clear input
    clearBtn.addEventListener('click', () => {
        newsInput.value = '';
        charCount.innerText = '0 characters';
        resultSection.classList.add('hidden');
    });

    // Close result
    closeResult.addEventListener('click', () => {
        resultSection.classList.add('hidden');
    });

    // Sample Text Data
    const samples = {
        real_economy: `The U.S. economy added 253,000 jobs in April, beating expectations and signaling resilience in the labor market despite rising interest rates and banking sector turmoil. The unemployment rate fell to 3.4 percent, matching a 54-year low, according to the Bureau of Labor Statistics. Wage growth also accelerated, with average hourly earnings rising 0.5 percent for the month and 4.4 percent from a year ago. The strong report complicates the Federal Reserve's path as it attempts to cool inflation without tipping the economy into a recession. "This is a very strong report," said Michael Gapen, head of U.S. economics at Bank of America. "The labor market is not showing any signs of cracking." Sectors leading job creation included professional and business services, health care, and leisure and hospitality. However, some areas showed signs of weakness, with construction and manufacturing payrolls remaining relatively flat. The report suggests that consumer spending may remain robust in the near term, supporting overall economic growth.`,

        fake_aliens: `Aliens have landed in New York City and are meeting with the President to discuss the transfer of advanced technology. NASA confirms the landing and states that the extraterrestrial visitors come in peace. Thousands of people have gathered in Times Square to witness this historic event. The aliens, who resemble tall, slender humanoids with blue skin, have promised to cure all diseases and solve the world's energy crisis. The President is expected to make a global address later this evening. Experts warn that this could be a sophisticated hologram or a government experiment, but eyewitnesses insist the craft is real. Stock markets have crashed worldwide as panic ensues, despite the peaceful message.`,

        real_tech: `WASHINGTON - U.S. lawmakers are moving forward with a bipartisan bill to regulate artificial intelligence, citing national security concerns. The proposed legislation would require tech companies to undergo safety audits before releasing powerful AI systems. Senate Majority Leader Chuck Schumer stated that the bill strikes a balance between innovation and public safety. "We cannot allow unchecked technology to threaten our democratic institutions," Schumer said during a press conference on Tuesday. Major tech CEOs have expressed tentative support for the regulation, though some warn it could stifle competition.`,

        fake_politics: `In a shocking turn of events, the Senate has voted unanimously to replace the national currency with Shiba Inu coins starting next month. The decision came after a secret midnight session where lawmakers were convinced by an anonymous tweet claiming "dog money is the future." Economists are baffled, but the President has already ordered the Treasury to begin minting physical Dogecoins. Meanwhile, the Supreme Court has declared that all future legal disputes will be settled by rock-paper-scissors matches televised on national TV. Critics argue this might destabilize the economy, but supporters claim it's "much more fun."`
    };

    // Handle Sample Buttons
    document.querySelectorAll('.sample-btn').forEach(btn => {
        btn.addEventListener('click', () => {
            const type = btn.dataset.type;
            if (samples[type]) {
                newsInput.value = samples[type];
                // Trigger input event to update char count
                newsInput.dispatchEvent(new Event('input'));
            }
        });
    });

    // Analyze News
    analyzeBtn.addEventListener('click', async () => {
        const text = newsInput.value.trim();

        if (!text) {
            alert("Please enter some text to analyze.");
            return;
        }

        // Loading state
        setLoading(true);
        resultSection.classList.add('hidden');

        try {
            const response = await fetch('/predict', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ text: text }),
            });

            if (!response.ok) {
                throw new Error('Network response was not ok');
            }

            const data = await response.json();
            showResult(data.prediction);

        } catch (error) {
            console.error('Error:', error);
            alert("An error occurred during analysis. Please try again.");
        } finally {
            setLoading(false);
        }
    });

    function setLoading(isLoading) {
        if (isLoading) {
            btnText.style.display = 'none';
            loader.style.display = 'block';
            analyzeBtn.disabled = true;
        } else {
            btnText.style.display = 'block';
            loader.style.display = 'none';
            analyzeBtn.disabled = false;
        }
    }

    function showResult(prediction) {
        resultSection.classList.remove('hidden');

        // Remove previous classes
        resultSection.classList.remove('fake-news', 'real-news');
        resultIcon.innerHTML = '';

        if (prediction === 'Fake News') {
            resultText.innerText = "Fake News Detected";
            resultText.style.color = "#ef4444";
            resultDesc.innerText = "Our model has identified patterns consistent with unreliable or fake news articles.";
            resultIcon.innerHTML = '<i class="fa-solid fa-triangle-exclamation" style="color: #ef4444;"></i>';
            resultSection.style.border = "1px solid #ef4444";
        } else {
            resultText.innerText = "Real News Detected";
            resultText.style.color = "#10b981";
            resultDesc.innerText = "This article appears to be consistent with credible news reporting.";
            resultIcon.innerHTML = '<i class="fa-solid fa-circle-check" style="color: #10b981;"></i>';
            resultSection.style.border = "1px solid #10b981";
        }
    }
});
