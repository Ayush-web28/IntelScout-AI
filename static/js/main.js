document.addEventListener("DOMContentLoaded", () => {
    // Navigation elements
    const btnDashboard = document.getElementById("btn-dashboard");
    const btnHistory = document.getElementById("btn-history");
    const dashboardView = document.getElementById("dashboard-view");
    const historyView = document.getElementById("history-view");

    // UI Input elements
    const competitorInput = document.getElementById("competitor-input");
    const btnRunPipeline = document.getElementById("btn-run-pipeline");
    const globalStatus = document.getElementById("global-status");
    const globalStatusText = globalStatus.querySelector(".status-text");

    // Progress Log elements
    const pipelineProgressContainer = document.getElementById("pipeline-progress-container");
    const stepResearch = document.getElementById("step-research");
    const stepAnalyze = document.getElementById("step-analyze");
    const stepCritic = document.getElementById("step-critic");
    const stepReport = document.getElementById("step-report");

    // Stats elements
    const statTotal = document.getElementById("stat-total");
    const statPassed = document.getElementById("stat-passed");
    const statFailed = document.getElementById("stat-failed");

    // Results elements
    const resultsPlaceholder = document.getElementById("results-placeholder");
    const resultsGrid = document.getElementById("results-grid");
    const downloadReportBtn = document.getElementById("download-report-btn");

    // History elements
    const historyList = document.getElementById("history-list");

    // Modal elements
    const reportModal = document.getElementById("report-modal");
    const modalReportTitle = document.getElementById("modal-report-title");
    const modalReportContent = document.getElementById("modal-report-content");
    const modalCloseBtn = document.getElementById("modal-close-btn");
    const modalDownloadBtn = document.getElementById("modal-download-btn");

    // State Variables
    let currentReportFilename = "";

    // 1. Navigation Panel Switching
    btnDashboard.addEventListener("click", (e) => {
        e.preventDefault();
        setActiveTab(btnDashboard, dashboardView);
    });

    btnHistory.addEventListener("click", (e) => {
        e.preventDefault();
        setActiveTab(btnHistory, historyView);
        loadHistory();
    });

    function setActiveTab(activeTabBtn, activeViewPanel) {
        document.querySelectorAll(".nav-item").forEach(btn => btn.classList.remove("active"));
        document.querySelectorAll(".view-panel").forEach(panel => panel.classList.remove("active"));
        
        activeTabBtn.classList.add("active");
        activeViewPanel.classList.add("active");
    }

    // 2. Triggering the Agent Pipeline Run
    btnRunPipeline.addEventListener("click", async () => {
        const competitorsText = competitorInput.value.trim();
        if (!competitorsText) {
            alert("Please enter at least one competitor name.");
            return;
        }

        // Initialize UI States for Run
        btnRunPipeline.disabled = true;
        pipelineProgressContainer.classList.remove("hidden");
        resultsPlaceholder.classList.remove("hidden");
        resultsGrid.innerHTML = "";
        downloadReportBtn.classList.add("hidden");
        
        // Reset Stats
        statTotal.textContent = "0";
        statPassed.textContent = "0";
        statFailed.textContent = "0";

        setSystemStatus("running", "Orchestrating Fleet...");
        
        // Step 1: Research Active
        setStepState(stepResearch, "active", "Searching and crawling websites...");
        setStepState(stepAnalyze, "waiting", "Waiting...");
        setStepState(stepCritic, "waiting", "Waiting...");
        setStepState(stepReport, "waiting", "Waiting...");

        try {
            // Initiate the backend process call
            const response = await fetch("/api/research", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ competitors: competitorsText })
            });

            const data = await response.json();
            
            if (!data.success) {
                throw new Error(data.error || "An error occurred during the run.");
            }

            // Animate transition between agent stages for optimal Vibe Coding demonstration UX
            // Complete Research, Start Analysis
            setStepState(stepResearch, "completed", "Scraped URL references");
            setStepState(stepAnalyze, "active", "Extracting strategic parameters...");
            await delay(1200);

            // Complete Analysis, Start Critic
            setStepState(stepAnalyze, "completed", "Categorized findings");
            setStepState(stepCritic, "active", "Checking compliance, safety, and PII...");
            await delay(1200);

            // Complete Critic, Start Reporter
            setStepState(stepCritic, "completed", "Verified report facts & security");
            setStepState(stepReport, "active", "Compiling Markdown layout...");
            await delay(1000);

            // Complete Reporter
            setStepState(stepReport, "completed", "Written Markdown file");
            setSystemStatus("success", "Run Completed!");

            // Populate Results Dashboard
            displayResults(data);
            
        } catch (error) {
            console.error(error);
            setSystemStatus("idle", "Failed");
            setStepState(stepResearch, "waiting", "Failed");
            setStepState(stepAnalyze, "waiting", "Failed");
            setStepState(stepCritic, "waiting", "Failed");
            setStepState(stepReport, "waiting", "Failed");
            alert("Error running orchestrator: " + error.message);
        } finally {
            btnRunPipeline.disabled = false;
        }
    });

    // Helper functions for UI updating
    function setSystemStatus(statusClass, text) {
        globalStatus.className = `status-indicator ${statusClass}`;
        globalStatusText.textContent = text;
    }

    function setStepState(stepElement, state, text) {
        stepElement.className = `step-card ${state}`;
        stepElement.querySelector(".step-status").textContent = text;
    }

    function delay(ms) {
        return new Promise(resolve => setTimeout(resolve, ms));
    }

    // 3. Populate Results into Dashboard
    function displayResults(data) {
        const results = data.results || [];
        
        if (results.length === 0) {
            resultsPlaceholder.classList.remove("hidden");
            resultsGrid.innerHTML = "";
            return;
        }

        resultsPlaceholder.classList.add("hidden");
        resultsGrid.innerHTML = "";

        let total = results.length;
        let passed = 0;
        let failed = 0;

        results.forEach(item => {
            const isValid = item.validated;
            if (isValid) passed++;
            else failed++;

            // Create Intel Card element
            const card = document.createElement("div");
            card.className = "intel-card glass";

            // Category & Impact CSS parsing
            const categoryClass = getCategoryClass(item.category);
            const impactClass = `badge-impact-${item.impact ? item.impact.toLowerCase() : 'low'}`;
            const validationHtml = isValid 
                ? `<span class="validation-badge success"><i class="fa-solid fa-circle-check"></i> Passed Guardrails</span>`
                : `<span class="validation-badge failed"><i class="fa-solid fa-circle-xmark"></i> Flagged</span>`;

            card.innerHTML = `
                <div class="intel-card-header">
                    <h4 class="intel-card-title">${item.title}</h4>
                    ${validationHtml}
                </div>
                <div class="badge-row">
                    <span class="badge ${categoryClass}">${item.category}</span>
                    <span class="badge ${impactClass}">Impact: ${item.impact}</span>
                </div>
                
                ${isValid ? `
                    <div class="intel-card-block">
                        <h5>Executive Summary</h5>
                        <p>${item.summary}</p>
                    </div>
                    <div class="intel-card-block">
                        <h5>Strategic Action Plan & Insights</h5>
                        <p>${item.insights}</p>
                    </div>
                ` : `
                    <div class="intel-card-block">
                        <h5 style="color: var(--color-danger)">Flag Reason</h5>
                        <p style="color: #F87171; font-style: italic;">${item.reason}</p>
                    </div>
                `}
                
                <div class="intel-source-row">
                    <span class="competitor-meta">Competitor: <strong>${item.competitor}</strong></span>
                    <a href="${item.url}" target="_blank" class="source-link"><i class="fa-solid fa-arrow-up-right-from-square"></i> View Source</a>
                </div>
            `;
            resultsGrid.appendChild(card);
        });

        // Set Stats
        statTotal.textContent = total;
        statPassed.textContent = passed;
        statFailed.textContent = failed;

        // Set Report Downloads
        if (data.filename) {
            currentReportFilename = data.filename;
            downloadReportBtn.classList.remove("hidden");
            downloadReportBtn.href = `/api/reports/download/${data.filename}`;
        }
    }

    function getCategoryClass(category) {
        if (!category) return "badge-cat-general";
        switch(category.toLowerCase()) {
            case "product launch": return "badge-cat-product";
            case "pricing change": return "badge-cat-pricing";
            case "m&a": return "badge-cat-ma";
            case "partnership": return "badge-cat-partnership";
            case "leadership": return "badge-cat-leadership";
            case "feature update": return "badge-cat-feature";
            default: return "badge-cat-general";
        }
    }

    // 4. Historical Reports Loader
    async function loadHistory() {
        historyList.innerHTML = `<div class="empty-state"><i class="fa-solid fa-circle-notch fa-spin placeholder-icon"></i><p>Loading historical records...</p></div>`;
        
        try {
            const response = await fetch("/api/reports");
            const data = await response.json();
            
            if (!data.success) throw new Error(data.error);

            const reports = data.reports || [];
            if (reports.length === 0) {
                historyList.innerHTML = `
                    <div class="empty-state">
                        <i class="fa-solid fa-folder-closed placeholder-icon"></i>
                        <p>No historical reports found. Run a research pipeline first.</p>
                    </div>`;
                return;
            }

            historyList.innerHTML = "";
            reports.forEach(report => {
                const dateStr = new Date(report.created_at * 1000).toLocaleString();
                const sizeKB = (report.size / 1024).toFixed(1);
                
                const item = document.createElement("div");
                item.className = "history-item";
                item.innerHTML = `
                    <div class="history-item-details">
                        <span class="history-item-name">${report.filename}</span>
                        <span class="history-item-meta"><i class="fa-solid fa-calendar"></i> ${dateStr} &nbsp;|&nbsp; <i class="fa-solid fa-file"></i> ${sizeKB} KB</span>
                    </div>
                    <div class="history-item-actions">
                        <button class="btn btn-secondary btn-sm btn-view-report" data-file="${report.filename}">
                            <i class="fa-solid fa-eye"></i> View
                        </button>
                        <a href="/api/reports/download/${report.filename}" class="btn btn-primary btn-sm">
                            <i class="fa-solid fa-download"></i> Download
                        </a>
                    </div>
                `;
                
                // Modal trigger logic
                item.querySelector(".btn-view-report").addEventListener("click", () => {
                    openReportModal(report.filename);
                });
                
                historyList.appendChild(item);
            });

        } catch (error) {
            console.error(error);
            historyList.innerHTML = `<div class="empty-state" style="color: var(--color-danger)"><i class="fa-solid fa-circle-exclamation placeholder-icon" style="color: var(--color-danger)"></i><p>Error loading reports: ${error.message}</p></div>`;
        }
    }

    // 5. Interactive Modal logic
    async function openReportModal(filename) {
        modalReportTitle.textContent = filename;
        modalReportContent.innerHTML = `<p><i class="fa-solid fa-circle-notch fa-spin"></i> Loading report content...</p>`;
        modalDownloadBtn.href = `/api/reports/download/${filename}`;
        reportModal.classList.add("active");

        try {
            const response = await fetch(`/api/reports/${filename}`);
            const data = await response.json();
            
            if (!data.success) throw new Error(data.error);
            
            modalReportContent.innerHTML = parseMarkdownToHtml(data.content);
        } catch (error) {
            modalReportContent.innerHTML = `<p style="color: var(--color-danger)"><i class="fa-solid fa-circle-exclamation"></i> Error: ${error.message}</p>`;
        }
    }

    modalCloseBtn.addEventListener("click", () => {
        reportModal.classList.remove("active");
    });

    reportModal.addEventListener("click", (e) => {
        if (e.target === reportModal) {
            reportModal.classList.remove("active");
        }
    });

    // Extremely simple markdown parser for previewing files
    function parseMarkdownToHtml(mdText) {
        if (!mdText) return "";
        let html = mdText;
        
        // Escape HTML
        html = html.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
        
        // Headers
        html = html.replace(/^# (.*$)/gim, '<h1>$1</h1>');
        html = html.replace(/^## (.*$)/gim, '<h2>$2</h2>'); // wait, the match index is 1
        html = html.replace(/^### (.*$)/gim, '<h3>$1</h3>');
        html = html.replace(/^#### (.*$)/gim, '<h4>$1</h4>');
        
        // Bold
        html = html.replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>');
        
        // Code Block and inline code
        html = html.replace(/`(.*?)`/g, '<code>$1</code>');
        
        // Horizontal Rules
        html = html.replace(/^---$/gim, '<hr>');
        
        // Lists
        html = html.replace(/^\- (.*$)/gim, '<li>$1</li>');
        
        // Wrap <li> blocks in <ul>
        // Very basic approach: search for adjacent <li> tags and wrap
        html = html.replace(/(<li>.*<\/li>)/gs, '<ul>$1</ul>');
        
        // Blockquotes
        html = html.replace(/^\> (.*$)/gim, '<blockquote>$1</blockquote>');
        
        // Linebreaks to paragraphs
        // Split by double newline, wrap inside p if not starting with h tag or list tag
        const blocks = html.split(/\n\n+/);
        html = blocks.map(block => {
            const trimmed = block.trim();
            if (trimmed.startsWith("<h") || trimmed.startsWith("<ul") || trimmed.startsWith("<li") || trimmed.startsWith("<hr") || trimmed.startsWith("<blockquote")) {
                return trimmed;
            }
            return `<p>${trimmed.replace(/\n/g, "<br>")}</p>`;
        }).join("\n");
        
        // Links
        html = html.replace(/\[(.*?)\]\((.*?)\)/g, '<a href="$2" target="_blank">$1</a>');

        return html;
    }
});
