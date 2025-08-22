fetch('/get_emotion_data')
    .then(response => response.json())
    .then(data => {
        const labels = Object.keys(data);
        const emotions = {};

        labels.forEach(page => {
            Object.entries(data[page]).forEach(([emotion, count]) => {
                if (!emotions[emotion]) emotions[emotion] = [];
                emotions[emotion].push(count);
            });
        });

        const datasets = Object.entries(emotions).map(([emotion, counts]) => ({
            label: emotion,
            data: counts,
            backgroundColor: `#${Math.floor(Math.random()*16777215).toString(16)}`
        }));

        new Chart(document.getElementById('emotionChart'), {
            type: 'bar',
            data: { labels: labels, datasets: datasets },
            options: { responsive: true }
        });
    });
