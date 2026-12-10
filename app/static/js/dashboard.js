
const ctx = document.getElementById("financeChart");

new Chart(ctx, {
    type: "line",

    data: {
        labels: ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul"],

        datasets: [
            {
                label: "Income",
                data: [3000, 3500, 3200, 4000, 4500, 4200, 5000],
                borderColor: "#3B82F6",
                backgroundColor: "rgba(59, 130, 246, 0.1)",
                tension: 0.4
            },
            {
                label: "Expenses",
                data: [1500, 1800, 1600, 2200, 2000, 2500, 2000],
                borderColor: "#F97316",
                backgroundColor: "rgba(249, 115, 22, 0.1)",
                tension: 0.4
            }
        ]
    },

    options: {
        responsive: true,   //make the chat adapt el screen size
        plugins: {
            legend: {
                position: "top"
            }
        },
        scales: {
            y: {
                beginAtZero: true
            }
        }
    }
});
