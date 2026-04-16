// // Global variables
// let currentSymbol = null;
// let currentDays = 30;
// let compareSymbol = null;
// let stockChart = null;
// let currentData = null;

// // Initialize on page load
// document.addEventListener('DOMContentLoaded', () => {
//     loadCompanies();
//     loadTopGainers();
//     loadMarketMood();
//     setupEventListeners();
    
//     // Refresh market mood every 30 seconds
//     setInterval(loadMarketMood, 30000);
// });

// // Setup event listeners
// function setupEventListeners() {
//     // Date range buttons
//     document.querySelectorAll('[data-days]').forEach(btn => {
//         btn.addEventListener('click', (e) => {
//             currentDays = parseInt(e.target.dataset.days);
//             if (currentSymbol) {
//                 loadStockData(currentSymbol, currentDays);
//             }
//             // Update active button style
//             document.querySelectorAll('[data-days]').forEach(b => b.classList.remove('active'));
//             e.target.classList.add('active');
//         });
//     });
    
//     // Search functionality
//     document.getElementById('searchInput').addEventListener('input', (e) => {
//         filterCompanies(e.target.value);
//     });
    
//     // Clear compare
//     document.getElementById('clearCompare').addEventListener('click', () => {
//         clearComparison();
//     });
// }

// // Load companies list
// async function loadCompanies() {
//     try {
//         const response = await fetch('/companies');
//         const companies = await response.json();
        
//         const companyList = document.getElementById('companyList');
//         companyList.innerHTML = '';
        
//         // Also populate compare dropdown
//         const compareSelect = document.getElementById('compareStock');
//         compareSelect.innerHTML = '<option value="">Select stock to compare</option>';
        
//         companies.forEach(company => {
//             const div = document.createElement('div');
//             div.className = 'company-item';
//             div.innerHTML = `
//                 <div class="company-symbol">${company.symbol}</div>
//                 <div class="company-name">${company.name}</div>
//             `;
//             div.onclick = () => selectStock(company.full_symbol, company.name);
//             companyList.appendChild(div);
            
//             // Add to compare dropdown
//             const option = document.createElement('option');
//             option.value = company.full_symbol;
//             option.textContent = `${company.symbol} - ${company.name}`;
//             compareSelect.appendChild(option);
//         });
        
//         // Auto-select first stock
//         if (companies.length > 0) {
//             selectStock(companies[0].full_symbol, companies[0].name);
//         }
//     } catch (error) {
//         console.error('Error loading companies:', error);
//     }
// }

// // Select a stock
// async function selectStock(symbol, name) {
//     currentSymbol = symbol;
//     document.getElementById('stockName').innerHTML = `${name} (${symbol.replace('.NS', '')})`;
    
//     // Update active state in company list
//     document.querySelectorAll('.company-item').forEach(item => {
//         if (item.querySelector('.company-symbol').textContent === symbol.replace('.NS', '')) {
//             item.classList.add('active');
//         } else {
//             item.classList.remove('active');
//         }
//     });
    
//     await loadStockData(symbol, currentDays);
//     await loadStockSummary(symbol);
// }

// // Load stock data
// async function loadStockData(symbol, days) {
//     try {
//         const response = await fetch(`/data/${encodeURIComponent(symbol)}?days=${days}`);
//         const data = await response.json();
//         currentData = data;
        
//         updateChart(data);
//         updateDataTable(data);
        
//         // If compare mode is active, update comparison
//         if (compareSymbol) {
//             loadComparison();
//         }
//     } catch (error) {
//         console.error('Error loading stock data:', error);
//     }
// }

// // Load stock summary
// async function loadStockSummary(symbol) {
//     try {
//         const response = await fetch(`/summary/${encodeURIComponent(symbol)}`);
//         const summary = await response.json();
        
//         const metricsDiv = document.getElementById('stockMetrics');
//         metricsDiv.innerHTML = `
//             <div class="metric-card">
//                 <div class="metric-label">Latest Price</div>
//                 <div class="metric-value">₹${summary.latest_price.toFixed(2)}</div>
//             </div>
//             <div class="metric-card">
//                 <div class="metric-label">52-Week High</div>
//                 <div class="metric-value">₹${summary['52_week_high'].toFixed(2)}</div>
//             </div>
//             <div class="metric-card">
//                 <div class="metric-label">52-Week Low</div>
//                 <div class="metric-value">₹${summary['52_week_low'].toFixed(2)}</div>
//             </div>
//             <div class="metric-card">
//                 <div class="metric-label">30-Day Avg Close</div>
//                 <div class="metric-value">₹${summary.avg_close.toFixed(2)}</div>
//             </div>
//             <div class="metric-card">
//                 <div class="metric-label">Volatility</div>
//                 <div class="metric-value">${(summary.volatility * 100).toFixed(2)}%</div>
//             </div>
//             <div class="metric-card">
//                 <div class="metric-label">Daily Return</div>
//                 <div class="metric-value ${summary.latest_return >= 0 ? 'positive' : 'negative'}">
//                     ${(summary.latest_return * 100).toFixed(2)}%
//                 </div>
//             </div>
//         `;
//     } catch (error) {
//         console.error('Error loading summary:', error);
//     }
// }

// // Update chart
// function updateChart(data) {
//     const dates = data.map(d => d.date);
//     const closes = data.map(d => d.close);
//     const ma7 = data.map(d => d.moving_avg_7);
//     const ma30 = data.map(d => d.moving_avg_30);
    
//     const ctx = document.getElementById('stockChart').getContext('2d');
    
//     if (stockChart) {
//         stockChart.destroy();
//     }
    
//     stockChart = new Chart(ctx, {
//         type: 'line',
//         data: {
//             labels: dates,
//             datasets: [
//                 {
//                     label: 'Closing Price',
//                     data: closes,
//                     borderColor: '#667eea',
//                     backgroundColor: 'rgba(102, 126, 234, 0.1)',
//                     fill: true,
//                     tension: 0.4
//                 },
//                 {
//                     label: '7-Day MA',
//                     data: ma7,
//                     borderColor: '#f59e0b',
//                     borderWidth: 2,
//                     borderDash: [5, 5],
//                     fill: false,
//                     tension: 0.4
//                 },
//                 {
//                     label: '30-Day MA',
//                     data: ma30,
//                     borderColor: '#10b981',
//                     borderWidth: 2,
//                     borderDash: [5, 5],
//                     fill: false,
//                     tension: 0.4
//                 }
//             ]
//         },
//         options: {
//             responsive: true,
//             maintainAspectRatio: true,
//             plugins: {
//                 legend: {
//                     position: 'top',
//                 },
//                 tooltip: {
//                     mode: 'index',
//                     intersect: false,
//                 }
//             },
//             scales: {
//                 y: {
//                     title: {
//                         display: true,
//                         text: 'Price (₹)'
//                     }
//                 },
//                 x: {
//                     title: {
//                         display: true,
//                         text: 'Date'
//                     }
//                 }
//             }
//         }
//     });
// }

// // Update data table
// function updateTable(data) {
//     const tbody = document.getElementById('tableBody');
//     tbody.innerHTML = '';
    
//     data.slice().reverse().forEach(row => {
//         const tr = document.createElement('tr');
//         tr.innerHTML = `
//             <td>${row.date}</td>
//             <td>₹${row.open.toFixed(2)}</td>
//             <td>₹${row.high.toFixed(2)}</td>
//             <td>₹${row.low.toFixed(2)}</td>
//             <td>₹${row.close.toFixed(2)}</td>
//             <td>${(row.volume / 1000000).toFixed(2)}M</td>
//             <td class="${row.daily_return >= 0 ? 'positive' : 'negative'}">
//                 ${(row.daily_return * 100).toFixed(2)}%
//             </td>
//         `;
//         tbody.appendChild(tr);
//     });
// }

// // Update data table
// function updateDataTable(data) {
//     const tbody = document.getElementById('tableBody');
//     tbody.innerHTML = '';
    
//     // Show last 20 records
//     const recentData = data.slice(-20).reverse();
    
//     recentData.forEach(row => {
//         const tr = document.createElement('tr');
//         tr.innerHTML = `
//             <td>${row.date}</td>
//             <td>₹${row.open.toFixed(2)}</td>
//             <td>₹${row.high.toFixed(2)}</td>
//             <td>₹${row.low.toFixed(2)}</td>
//             <td>₹${row.close.toFixed(2)}</td>
//             <td>${(row.volume / 1000000).toFixed(2)}M</td>
//             <td class="${row.daily_return >= 0 ? 'positive' : 'negative'}">
//                 ${(row.daily_return * 100).toFixed(2)}%
//             </td>
//         `;
//         tbody.appendChild(tr);
//     });
// }

// // Load top gainers
// async function loadTopGainers() {
//     try {
//         const response = await fetch('/top-gainers?days=7');
//         const gainers = await response.json();
        
//         const container = document.getElementById('topGainers');
//         if (gainers.length === 0) {
//             container.innerHTML = '<div class="loading">No data available</div>';
//             return;
//         }
        
//         container.innerHTML = gainers.slice(0, 5).map(gainer => `
//             <div class="gainer-item" onclick="selectStock('${gainer.symbol}', '${gainer.name}')" style="cursor: pointer;">
//                 <span class="gainer-symbol">${gainer.symbol.replace('.NS', '')}</span>
//                 <span class="gainer-return ${gainer.returns >= 0 ? '' : 'negative'}">
//                     ${(gainer.returns * 100).toFixed(2)}%
//                 </span>
//                 <div class="gainer-name" style="font-size: 10px; color: #666;">${gainer.name}</div>
//             </div>
//         `).join('');
//     } catch (error) {
//         console.error('Error loading gainers:', error);
//     }
// }

// // Load market mood
// async function loadMarketMood() {
//     try {
//         const response = await fetch('/market-mood');
//         const mood = await response.json();
        
//         const moodElement = document.querySelector('.mood-value');
//         moodElement.innerHTML = `${mood.mood} (Index: ${mood.index})`;
//         moodElement.style.color = mood.mood.includes('Bullish') ? '#10b981' : 
//                                    mood.mood.includes('Bearish') ? '#ef4444' : '#f59e0b';
//     } catch (error) {
//         console.error('Error loading market mood:', error);
//     }
// }

// // Load comparison
// async function loadComparison() {
//     if (!currentSymbol || !compareSymbol) return;
    
//     try {
//         const response = await fetch(`/compare?symbol1=${encodeURIComponent(currentSymbol)}&symbol2=${encodeURIComponent(compareSymbol)}`);
//         const data = await response.json();
        
//         document.getElementById('compareChartContainer').style.display = 'block';
        
//         const dates = data.map(d => d.date);
//         const normalized1 = data.map(d => d[`${currentSymbol}_normalized`]);
//         const normalized2 = data.map(d => d[`${compareSymbol}_normalized`]);
        
//         const trace1 = {
//             x: dates,
//             y: normalized1,
//             name: currentSymbol.replace('.NS', ''),
//             type: 'scatter',
//             mode: 'lines'
//         };
        
//         const trace2 = {
//             x: dates,
//             y: normalized2,
//             name: compareSymbol.replace('.NS', ''),
//             type: 'scatter',
//             mode: 'lines'
//         };
        
//         const layout = {
//             title: 'Normalized Performance Comparison (Base = 100)',
//             xaxis: { title: 'Date' },
//             yaxis: { title: 'Normalized Price' },
//             hovermode: 'closest'
//         };
        
//         Plotly.newPlot('compareChart', [trace1, trace2], layout);
//     } catch (error) {
//         console.error('Error loading comparison:', error);
//     }
// }

// // Start comparison
// function startComparison() {
//     const select = document.getElementById('compareStock');
//     compareSymbol = select.value;
    
//     if (compareSymbol && currentSymbol !== compareSymbol) {
//         document.getElementById('compareControls').style.display = 'flex';
//         loadComparison();
//     }
// }

// // Clear comparison
// function clearComparison() {
//     compareSymbol = null;
//     document.getElementById('compareControls').style.display = 'none';
//     document.getElementById('compareChartContainer').style.display = 'none';
//     document.getElementById('compareStock').value = '';
// }

// // Filter companies
// function filterCompanies(searchTerm) {
//     const items = document.querySelectorAll('.company-item');
//     items.forEach(item => {
//         const text = item.textContent.toLowerCase();
//         if (text.includes(searchTerm.toLowerCase())) {
//             item.style.display = 'block';
//         } else {
//             item.style.display = 'none';
//         }
//     });
// }

// // Expose functions globally
// window.selectStock = selectStock;
// window.startComparison = startComparison;


// Global variables
let currentSymbol = null;
let currentDays = 30;
let compareSymbol = null;
let stockChart = null;
let currentData = null;
let chartType = 'line';
let compareChartType = 'line';

// Initialize on page load
document.addEventListener('DOMContentLoaded', () => {
    loadCompanies();
    loadTopGainers();
    loadMarketMood();
    updateTime();
    setupEventListeners();
    setGreeting();
    
    // Refresh every 60 seconds
    setInterval(() => {
        if (currentSymbol) {
            refreshData();
        }
        loadMarketMood();
    }, 60000);
    
    setInterval(updateTime, 1000);
});

// Setup event listeners
function setupEventListeners() {
    document.querySelectorAll('[data-days]').forEach(btn => {
        btn.addEventListener('click', (e) => {
            currentDays = parseInt(e.target.closest('[data-days]').dataset.days);
            if (currentSymbol) {
                loadStockData(currentSymbol, currentDays);
            }
            document.querySelectorAll('[data-days]').forEach(b => b.classList.remove('active'));
            e.target.closest('[data-days]').classList.add('active');
        });
    });
    
    document.getElementById('searchInput').addEventListener('input', (e) => {
        filterCompanies(e.target.value);
    });
    
    document.getElementById('compareStock').addEventListener('change', (e) => {
        if (e.target.value && currentSymbol !== e.target.value) {
            compareSymbol = e.target.value;
            loadComparison();
        }
    });
}

// Set greeting based on time
function setGreeting() {
    const hour = new Date().getHours();
    const greetingElement = document.getElementById('greeting');
    if (hour < 12) greetingElement.textContent = 'Good morning,';
    else if (hour < 18) greetingElement.textContent = 'Good afternoon,';
    else greetingElement.textContent = 'Good evening,';
}

// Update time display
function updateTime() {
    const now = new Date();
    const timeString = now.toLocaleTimeString('en-US', { 
        hour: '2-digit', 
        minute: '2-digit',
        second: '2-digit'
    });
    document.querySelector('.time-display span').textContent = timeString;
}

// Show toast notification
function showToast(message, type = 'success') {
    const toast = document.getElementById('toast');
    const toastMessage = document.getElementById('toastMessage');
    const icon = toast.querySelector('i');
    
    toastMessage.textContent = message;
    icon.className = type === 'success' ? 'fas fa-check-circle' : 'fas fa-exclamation-circle';
    toast.style.background = type === 'success' ? '#10b981' : '#ef4444';
    toast.style.color = 'white';
    
    toast.classList.add('show');
    setTimeout(() => {
        toast.classList.remove('show');
    }, 3000);
}

// Load companies list
async function loadCompanies() {
    try {
        const response = await fetch('/companies');
        const companies = await response.json();
        
        const companyList = document.getElementById('companyList');
        document.getElementById('companyCount').textContent = companies.length;
        companyList.innerHTML = '';
        
        const compareSelect = document.getElementById('compareStock');
        compareSelect.innerHTML = '<option value="">Select stock to compare</option>';
        
        companies.forEach(company => {
            const div = document.createElement('div');
            div.className = 'company-item-modern';
            div.innerHTML = `
                <div class="company-symbol-modern">${company.symbol}</div>
                <div class="company-name-modern">${company.name}</div>
            `;
            div.onclick = () => selectStock(company.full_symbol, company.name);
            companyList.appendChild(div);
            
            const option = document.createElement('option');
            option.value = company.full_symbol;
            option.textContent = `${company.symbol} - ${company.name}`;
            compareSelect.appendChild(option);
        });
        
        if (companies.length > 0) {
            selectStock(companies[0].full_symbol, companies[0].name);
        }
    } catch (error) {
        console.error('Error loading companies:', error);
        showToast('Error loading companies', 'error');
    }
}

// Select a stock
async function selectStock(symbol, name) {
    currentSymbol = symbol;
    document.getElementById('stockName').innerHTML = name;
    document.getElementById('stockHero').style.display = 'block';
    
    document.querySelectorAll('.company-item-modern').forEach(item => {
        if (item.querySelector('.company-symbol-modern').textContent === symbol.replace('.NS', '')) {
            item.classList.add('active');
        } else {
            item.classList.remove('active');
        }
    });
    
    await loadStockData(symbol, currentDays);
    await loadStockSummary(symbol);
}

// Load stock data
async function loadStockData(symbol, days) {
    try {
        const response = await fetch(`/data/${encodeURIComponent(symbol)}?days=${days}`);
        const data = await response.json();
        currentData = data;
        
        updateChart(data);
        updateDataTable(data);
        
        if (compareSymbol) {
            loadComparison();
        }
        
        showToast(`Loaded ${days} days of data for ${symbol}`, 'success');
    } catch (error) {
        console.error('Error loading stock data:', error);
        showToast('Error loading stock data', 'error');
    }
}

// Load stock summary
async function loadStockSummary(symbol) {
    try {
        const response = await fetch(`/summary/${encodeURIComponent(symbol)}`);
        const summary = await response.json();
        
        const metricsDiv = document.getElementById('stockMetrics');
        metricsDiv.innerHTML = `
            <div class="metric-card-modern">
                <div class="metric-label-modern">Latest Price</div>
                <div class="metric-value-modern">₹${summary.latest_price.toFixed(2)}</div>
                <div class="metric-sub">as of today</div>
            </div>
            <div class="metric-card-modern">
                <div class="metric-label-modern">52-Week High</div>
                <div class="metric-value-modern">₹${summary['52_week_high'].toFixed(2)}</div>
                <div class="metric-sub">yearly peak</div>
            </div>
            <div class="metric-card-modern">
                <div class="metric-label-modern">52-Week Low</div>
                <div class="metric-value-modern">₹${summary['52_week_low'].toFixed(2)}</div>
                <div class="metric-sub">yearly bottom</div>
            </div>
            <div class="metric-card-modern">
                <div class="metric-label-modern">30-Day Avg</div>
                <div class="metric-value-modern">₹${summary.avg_close.toFixed(2)}</div>
                <div class="metric-sub">moving average</div>
            </div>
            <div class="metric-card-modern">
                <div class="metric-label-modern">Volatility</div>
                <div class="metric-value-modern">${(summary.volatility * 100).toFixed(2)}%</div>
                <div class="metric-sub">risk indicator</div>
            </div>
            <div class="metric-card-modern">
                <div class="metric-label-modern">Daily Return</div>
                <div class="metric-value-modern ${summary.latest_return >= 0 ? 'positive' : 'negative'}">
                    ${(summary.latest_return * 100).toFixed(2)}%
                </div>
                <div class="metric-sub">today's change</div>
            </div>
        `;
    } catch (error) {
        console.error('Error loading summary:', error);
    }
}

// Update chart
function updateChart(data) {
    const dates = data.map(d => d.date);
    const closes = data.map(d => d.close);
    const ma7 = data.map(d => d.moving_avg_7);
    const ma30 = data.map(d => d.moving_avg_30);
    
    const ctx = document.getElementById('stockChart').getContext('2d');
    
    if (stockChart) {
        stockChart.destroy();
    }
    
    stockChart = new Chart(ctx, {
        type: chartType === 'line' ? 'line' : 'line',
        data: {
            labels: dates,
            datasets: [
                {
                    label: 'Closing Price',
                    data: closes,
                    borderColor: '#667eea',
                    backgroundColor: chartType === 'line' ? 'rgba(102, 126, 234, 0.1)' : '#667eea',
                    fill: chartType === 'line',
                    tension: 0.4,
                    borderWidth: 3,
                    pointRadius: 2,
                    pointHoverRadius: 6
                },
                {
                    label: '7-Day MA',
                    data: ma7,
                    borderColor: '#f59e0b',
                    borderWidth: 2,
                    borderDash: [5, 5],
                    fill: false,
                    tension: 0.4,
                    pointRadius: 0
                },
                {
                    label: '30-Day MA',
                    data: ma30,
                    borderColor: '#10b981',
                    borderWidth: 2,
                    borderDash: [5, 5],
                    fill: false,
                    tension: 0.4,
                    pointRadius: 0
                }
            ]
        },
        options: {
            responsive: true,
            maintainAspectRatio: true,
            plugins: {
                legend: {
                    position: 'top',
                    labels: {
                        usePointStyle: true,
                        boxWidth: 10
                    }
                },
                tooltip: {
                    mode: 'index',
                    intersect: false,
                    backgroundColor: 'rgba(0,0,0,0.8)',
                    titleColor: 'white',
                    bodyColor: '#ddd'
                }
            },
            scales: {
                y: {
                    title: {
                        display: true,
                        text: 'Price (₹)',
                        color: '#666'
                    },
                    grid: {
                        color: 'rgba(0,0,0,0.05)'
                    }
                },
                x: {
                    title: {
                        display: true,
                        text: 'Date',
                        color: '#666'
                    },
                    grid: {
                        display: false
                    }
                }
            }
        }
    });
}

// Update data table
function updateDataTable(data) {
    const tbody = document.getElementById('tableBody');
    tbody.innerHTML = '';
    
    const recentData = data.slice(-20).reverse();
    
    recentData.forEach(row => {
        const tr = document.createElement('tr');
        tr.innerHTML = `
            <td>${row.date}</td>
            <td>₹${row.open.toFixed(2)}</td>
            <td>₹${row.high.toFixed(2)}</td>
            <td>₹${row.low.toFixed(2)}</td>
            <td>₹${row.close.toFixed(2)}</td>
            <td>${(row.volume / 1000000).toFixed(2)}M</td>
            <td style="color: ${row.daily_return >= 0 ? '#10b981' : '#ef4444'}; font-weight: 600;">
                ${(row.daily_return * 100).toFixed(2)}%
            </td>
        `;
        tbody.appendChild(tr);
    });
}

// Load top gainers
async function loadTopGainers() {
    try {
        const response = await fetch('/top-gainers?days=7');
        const gainers = await response.json();
        
        const container = document.getElementById('topGainers');
        if (gainers.length === 0) {
            container.innerHTML = '<div class="empty-state">No data available</div>';
            return;
        }
        
        container.innerHTML = gainers.slice(0, 5).map(gainer => `
            <div class="gainer-item-modern" onclick="selectStock('${gainer.symbol}', '${gainer.name}')">
                <div class="gainer-header">
                    <span class="gainer-symbol-modern">${gainer.symbol.replace('.NS', '')}</span>
                    <span class="gainer-return-modern ${gainer.returns >= 0 ? '' : 'negative'}">
                        ${(gainer.returns * 100).toFixed(2)}%
                    </span>
                </div>
                <div class="gainer-name-modern">${gainer.name}</div>
            </div>
        `).join('');
    } catch (error) {
        console.error('Error loading gainers:', error);
    }
}

// Load market mood
async function loadMarketMood() {
    try {
        const response = await fetch('/market-mood');
        const mood = await response.json();
        
        const moodElement = document.querySelector('.mood-value');
        const moodIcon = document.querySelector('.mood-icon i');
        
        moodElement.innerHTML = `${mood.mood} (${mood.index})`;
        
        if (mood.mood.includes('Bullish')) {
            moodIcon.className = 'fas fa-bullhorn';
        } else if (mood.mood.includes('Bearish')) {
            moodIcon.className = 'fas fa-bear';
        } else {
            moodIcon.className = 'fas fa-chart-line';
        }
    } catch (error) {
        console.error('Error loading market mood:', error);
    }
}

// Load comparison
async function loadComparison() {
    if (!currentSymbol || !compareSymbol) return;
    
    try {
        const response = await fetch(`/compare?symbol1=${encodeURIComponent(currentSymbol)}&symbol2=${encodeURIComponent(compareSymbol)}`);
        const data = await response.json();
        
        document.getElementById('compareChartCard').style.display = 'block';
        
        const dates = data.map(d => d.date);
        const normalized1 = data.map(d => d[`${currentSymbol}_normalized`]);
        const normalized2 = data.map(d => d[`${compareSymbol}_normalized`]);
        
        const trace1 = {
            x: dates,
            y: normalized1,
            name: currentSymbol.replace('.NS', ''),
            type: compareChartType === 'line' ? 'scatter' : 'bar',
            mode: 'lines',
            line: { width: 3, color: '#667eea' },
            marker: { color: '#667eea' }
        };
        
        const trace2 = {
            x: dates,
            y: normalized2,
            name: compareSymbol.replace('.NS', ''),
            type: compareChartType === 'line' ? 'scatter' : 'bar',
            mode: 'lines',
            line: { width: 3, color: '#f59e0b' },
            marker: { color: '#f59e0b' }
        };
        
        const layout = {
            title: 'Normalized Performance (Base = 100)',
            xaxis: { title: 'Date', gridcolor: '#eee' },
            yaxis: { title: 'Normalized Price', gridcolor: '#eee' },
            hovermode: 'closest',
            paper_bgcolor: 'white',
            plot_bgcolor: 'white',
            font: { family: 'Inter, sans-serif' }
        };
        
        Plotly.newPlot('compareChart', [trace1, trace2], layout, { responsive: true });
    } catch (error) {
        console.error('Error loading comparison:', error);
    }
}

// Toggle compare mode
function toggleCompareMode() {
    const compareMode = document.getElementById('compareMode');
    if (compareMode.style.display === 'none') {
        compareMode.style.display = 'block';
        document.getElementById('compareBtn').style.background = '#667eea';
        document.getElementById('compareBtn').style.color = 'white';
        showToast('Compare mode activated', 'success');
    } else {
        compareMode.style.display = 'none';
        document.getElementById('compareBtn').style.background = 'white';
        document.getElementById('compareBtn').style.color = '#333';
        clearComparison();
    }
}

// Clear comparison
function clearComparison() {
    compareSymbol = null;
    document.getElementById('compareChartCard').style.display = 'none';
    document.getElementById('compareStock').value = '';
    document.getElementById('compareMode').style.display = 'none';
    document.getElementById('compareBtn').style.background = 'white';
    document.getElementById('compareBtn').style.color = '#333';
}

// Refresh data
async function refreshData() {
    if (currentSymbol) {
        showToast('Refreshing data...', 'success');
        await loadStockData(currentSymbol, currentDays);
        await loadStockSummary(currentSymbol);
        await loadTopGainers();
        await loadMarketMood();
    }
}

// Toggle chart type
function toggleChartType(type) {
    chartType = type;
    if (currentData) {
        updateChart(currentData);
    }
    document.querySelectorAll('.chart-type-btn').forEach(btn => {
        btn.classList.remove('active');
    });
    event.target.closest('.chart-type-btn').classList.add('active');
}

// Toggle compare chart type
function toggleCompareChartType(type) {
    compareChartType = type;
    if (compareSymbol) {
        loadComparison();
    }
    document.querySelectorAll('#compareChartCard .chart-type-btn').forEach(btn => {
        btn.classList.remove('active');
    });
    event.target.closest('.chart-type-btn').classList.add('active');
}

// Export data
function exportData() {
    if (!currentData) {
        showToast('No data to export', 'error');
        return;
    }
    
    const csv = convertToCSV(currentData);
    const blob = new Blob([csv], { type: 'text/csv' });
    const url = window.URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = `${currentSymbol}_stock_data.csv`;
    a.click();
    window.URL.revokeObjectURL(url);
    showToast('Data exported successfully!', 'success');
}

// Convert to CSV
function convertToCSV(data) {
    const headers = ['Date', 'Open', 'High', 'Low', 'Close', 'Volume', 'Daily Return'];
    const rows = data.map(row => [
        row.date,
        row.open,
        row.high,
        row.low,
        row.close,
        row.volume,
        row.daily_return
    ]);
    return [headers, ...rows].map(row => row.join(',')).join('\n');
}

// Toggle fullscreen
function toggleFullscreen() {
    if (!document.fullscreenElement) {
        document.documentElement.requestFullscreen();
        showToast('Fullscreen mode activated', 'success');
    } else {
        document.exitFullscreen();
    }
}

// Filter companies
function filterCompanies(searchTerm) {
    const items = document.querySelectorAll('.company-item-modern');
    items.forEach(item => {
        const text = item.textContent.toLowerCase();
        if (text.includes(searchTerm.toLowerCase())) {
            item.style.display = 'block';
        } else {
            item.style.display = 'none';
        }
    });
}

// Make functions global
window.selectStock = selectStock;
window.toggleCompareMode = toggleCompareMode;
window.clearComparison = clearComparison;
window.refreshData = refreshData;
window.toggleChartType = toggleChartType;
window.toggleCompareChartType = toggleCompareChartType;
window.exportData = exportData;
window.toggleFullscreen = toggleFullscreen;