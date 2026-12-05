
document.addEventListener("DOMContentLoaded", function () {

    // Read profitability data provided by Flask
    const dataElement = document.getElementById("profitability-data");
    const chartContainer = document.getElementById("profitability-chart");

    if (!dataElement || !chartContainer) {
        return;
    }

    const profitabilityData = JSON.parse(dataElement.textContent);

    // Only include menu items with completed recipes
    const completedItems = profitabilityData.filter(item =>
        item.ingredient_count > 0 &&
        item.food_cost_percentage !== null
    );

    // Sort items from highest to lowest gross profit
    completedItems.sort((a, b) =>
        b.gross_profit - a.gross_profit
    );

    if (completedItems.length === 0) {
        chartContainer.textContent =
            "No completed recipes available for comparison.";
        return;
    }

    // Find the largest profit value for chart scaling
    const maxProfit = Math.max(
        ...completedItems.map(item => Math.abs(item.gross_profit))
    );

    chartContainer.replaceChildren();

    completedItems.forEach(item => {

        const row = document.createElement("div");
        row.className = "profitability-row";

        const label = document.createElement("div");
        label.className = "profitability-label";
        label.textContent = item.name;

        const barContainer = document.createElement("div");
        barContainer.className = "profitability-bar-container";

        const bar = document.createElement("div");
        bar.className = "profitability-bar";

        const barWidth = maxProfit === 0
            ? 0
            : (Math.abs(item.gross_profit) / maxProfit) * 100;

        bar.style.width = `${barWidth}%`;

        if (item.gross_profit < 0) {
            bar.classList.add("negative-profit");
        }

        const value = document.createElement("span");
        value.className = "profitability-value";
        value.textContent =
            `$${Number(item.gross_profit).toFixed(2)}`;

        barContainer.appendChild(bar);
        barContainer.appendChild(value);

        row.appendChild(label);
        row.appendChild(barContainer);

        chartContainer.appendChild(row);
    });

});