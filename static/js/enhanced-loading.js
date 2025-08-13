/**
 * Enhanced Loading States with Progress Indicators
 * Sprint 1: Performance Foundation - Loading State Improvements
 */

class EnhancedMealPlanLoader {
    constructor() {
        this.stages = [
            { id: 'analyzing', text: 'Analyzing your preferences...', duration: 1000 },
            { id: 'filtering', text: 'Filtering meal templates...', duration: 800 },
            { id: 'selecting', text: 'Selecting optimal meals...', duration: 1200 },
            { id: 'optimizing', text: 'Optimizing nutrition balance...', duration: 900 },
            { id: 'finalizing', text: 'Finalizing your meal plan...', duration: 600 }
        ];
        
        this.currentStage = 0;
        this.totalStages = this.stages.length;
        this.startTime = null;
        this.estimatedTime = 5000; // 5 seconds target
        this.progressInterval = null;
        this.stageTimeout = null;
    }

    show() {
        this.startTime = Date.now();
        this.currentStage = 0;
        
        // Create modal HTML
        const modalHTML = `
            <div class="modal fade" id="enhancedLoadingModal" tabindex="-1" aria-hidden="true" data-bs-backdrop="static">
                <div class="modal-dialog modal-dialog-centered">
                    <div class="modal-content">
                        <div class="modal-body text-center p-4">
                            <!-- Main Progress Circle -->
                            <div class="progress-circle-container mb-4">
                                <div class="progress-circle">
                                    <svg viewBox="0 0 100 100" class="progress-ring">
                                        <circle cx="50" cy="50" r="45" class="progress-ring-background"/>
                                        <circle cx="50" cy="50" r="45" class="progress-ring-progress" id="progressCircle"/>
                                    </svg>
                                    <div class="progress-percentage" id="progressPercentage">0%</div>
                                </div>
                            </div>
                            
                            <!-- Current Stage -->
                            <h5 class="mb-3" id="currentStage">Starting meal plan generation...</h5>
                            
                            <!-- Stage Progress Bar -->
                            <div class="progress mb-3" style="height: 8px;">
                                <div class="progress-bar progress-bar-striped progress-bar-animated bg-primary" 
                                     role="progressbar" id="stageProgress" style="width: 0%"></div>
                            </div>
                            
                            <!-- Time Estimate -->
                            <div class="d-flex justify-content-between text-muted small">
                                <span id="elapsedTime">0s</span>
                                <span>Target: <5s</span>
                                <span id="estimatedRemaining">~5s remaining</span>
                            </div>
                            
                            <!-- Stage Indicators -->
                            <div class="stage-indicators mt-4">
                                <div class="d-flex justify-content-between">
                                    ${this.stages.map((stage, index) => `
                                        <div class="stage-indicator" id="stage-${index}">
                                            <div class="stage-dot"></div>
                                            <small class="stage-label">${stage.text.split(' ')[0]}</small>
                                        </div>
                                    `).join('')}
                                </div>
                            </div>
                            
                            <!-- Performance Stats (for development) -->
                            <div class="performance-stats mt-3 text-muted small" style="display: none;" id="perfStats">
                                <div>Cache: <span id="cacheStatus">Checking...</span></div>
                                <div>API: <span id="apiStatus">Connecting...</span></div>
                            </div>
                            
                            <!-- Cancel Button -->
                            <button type="button" class="btn btn-outline-secondary btn-sm mt-3" id="cancelGeneration">
                                Cancel
                            </button>
                        </div>
                    </div>
                </div>
            </div>
        `;

        // Remove existing modal
        const existing = document.getElementById('enhancedLoadingModal');
        if (existing) existing.remove();

        // Add to DOM
        document.body.insertAdjacentHTML('beforeend', modalHTML);

        // Show modal
        const modal = new bootstrap.Modal(document.getElementById('enhancedLoadingModal'));
        modal.show();

        // Start progress
        this.startProgress();
        
        // Setup cancel button
        document.getElementById('cancelGeneration').addEventListener('click', () => {
            this.cancel();
        });

        return modal;
    }

    startProgress() {
        this.updateStage(0);
        
        // Update elapsed time every 100ms
        this.progressInterval = setInterval(() => {
            this.updateElapsedTime();
        }, 100);
    }

    updateStage(stageIndex) {
        if (stageIndex >= this.totalStages) return;
        
        this.currentStage = stageIndex;
        const stage = this.stages[stageIndex];
        
        // Update current stage text
        document.getElementById('currentStage').textContent = stage.text;
        
        // Update overall progress
        const overallProgress = ((stageIndex + 1) / this.totalStages) * 100;
        this.updateProgressCircle(overallProgress);
        
        // Update stage indicators
        this.updateStageIndicators(stageIndex);
        
        // Auto-advance to next stage
        if (stageIndex < this.totalStages - 1) {
            this.stageTimeout = setTimeout(() => {
                this.updateStage(stageIndex + 1);
            }, stage.duration);
        }
    }

    updateProgressCircle(percentage) {
        const circle = document.getElementById('progressCircle');
        const percentageText = document.getElementById('progressPercentage');
        
        if (circle && percentageText) {
            const circumference = 2 * Math.PI * 45; // r = 45
            const offset = circumference - (percentage / 100) * circumference;
            
            circle.style.strokeDasharray = circumference;
            circle.style.strokeDashoffset = offset;
            percentageText.textContent = Math.round(percentage) + '%';
        }
    }

    updateStageIndicators(currentStage) {
        this.stages.forEach((stage, index) => {
            const indicator = document.getElementById(`stage-${index}`);
            if (indicator) {
                indicator.classList.remove('active', 'completed');
                
                if (index < currentStage) {
                    indicator.classList.add('completed');
                } else if (index === currentStage) {
                    indicator.classList.add('active');
                }
            }
        });
    }

    updateElapsedTime() {
        if (!this.startTime) return;
        
        const elapsed = (Date.now() - this.startTime) / 1000;
        const remaining = Math.max(0, this.estimatedTime / 1000 - elapsed);
        
        const elapsedEl = document.getElementById('elapsedTime');
        const remainingEl = document.getElementById('estimatedRemaining');
        
        if (elapsedEl) {
            elapsedEl.textContent = elapsed.toFixed(1) + 's';
        }
        
        if (remainingEl) {
            if (remaining > 0) {
                remainingEl.textContent = `~${remaining.toFixed(1)}s remaining`;
            } else {
                remainingEl.textContent = 'Almost done...';
            }
        }
        
        // Performance warning if taking too long
        if (elapsed > 5 && this.currentStage < this.totalStages - 1) {
            this.showPerformanceWarning();
        }
    }

    showPerformanceWarning() {
        const currentStageEl = document.getElementById('currentStage');
        if (currentStageEl && !currentStageEl.classList.contains('warning-shown')) {
            currentStageEl.innerHTML = `
                <i class="fas fa-clock text-warning me-2"></i>
                Taking longer than expected...
            `;
            currentStageEl.classList.add('warning-shown');
        }
    }

    updateCacheStatus(isHit) {
        const cacheStatus = document.getElementById('cacheStatus');
        if (cacheStatus) {
            cacheStatus.innerHTML = isHit 
                ? '<i class="fas fa-check text-success"></i> Hit' 
                : '<i class="fas fa-times text-warning"></i> Miss';
        }
    }

    updateApiStatus(responseTime) {
        const apiStatus = document.getElementById('apiStatus');
        if (apiStatus) {
            const isGood = responseTime < 200;
            apiStatus.innerHTML = isGood 
                ? `<i class="fas fa-check text-success"></i> ${responseTime}ms`
                : `<i class="fas fa-exclamation-triangle text-warning"></i> ${responseTime}ms`;
        }
    }

    complete() {
        // Clear intervals and timeouts
        if (this.progressInterval) {
            clearInterval(this.progressInterval);
        }
        if (this.stageTimeout) {
            clearTimeout(this.stageTimeout);
        }
        
        // Show completion
        this.updateProgressCircle(100);
        document.getElementById('currentStage').innerHTML = `
            <i class="fas fa-check-circle text-success me-2"></i>
            Meal plan generated successfully!
        `;
        
        // Calculate final time
        const totalTime = (Date.now() - this.startTime) / 1000;
        const targetMet = totalTime < 5;
        
        document.getElementById('elapsedTime').innerHTML = targetMet 
            ? `<span class="text-success">${totalTime.toFixed(1)}s</span>`
            : `<span class="text-warning">${totalTime.toFixed(1)}s</span>`;
        
        document.getElementById('estimatedRemaining').innerHTML = targetMet
            ? '<span class="text-success">Target achieved!</span>'
            : '<span class="text-warning">Above target</span>';
        
        // Hide after a brief delay
        setTimeout(() => {
            this.hide();
        }, 1000);
    }

    hide() {
        const modal = bootstrap.Modal.getInstance(document.getElementById('enhancedLoadingModal'));
        if (modal) {
            modal.hide();
        }
        
        // Clean up intervals
        if (this.progressInterval) {
            clearInterval(this.progressInterval);
        }
        if (this.stageTimeout) {
            clearTimeout(this.stageTimeout);
        }
    }

    cancel() {
        this.hide();
        // Could add API cancellation logic here
        window.location.reload(); // Simple approach for now
    }

    error(message) {
        // Clear intervals
        if (this.progressInterval) {
            clearInterval(this.progressInterval);
        }
        if (this.stageTimeout) {
            clearTimeout(this.stageTimeout);
        }
        
        // Show error state
        document.getElementById('currentStage').innerHTML = `
            <i class="fas fa-exclamation-triangle text-danger me-2"></i>
            ${message || 'An error occurred'}
        `;
        
        // Update progress to show error
        const circle = document.getElementById('progressCircle');
        if (circle) {
            circle.style.stroke = '#dc3545'; // Red color
        }
        
        // Hide after delay
        setTimeout(() => {
            this.hide();
        }, 3000);
    }
}

// Enhanced CSS for the loading states
const enhancedLoadingCSS = `
<style>
.progress-circle-container {
    position: relative;
    width: 120px;
    height: 120px;
    margin: 0 auto;
}

.progress-circle {
    position: relative;
    width: 100%;
    height: 100%;
}

.progress-ring {
    width: 100%;
    height: 100%;
    transform: rotate(-90deg);
}

.progress-ring-background {
    fill: none;
    stroke: #e9ecef;
    stroke-width: 4;
}

.progress-ring-progress {
    fill: none;
    stroke: #0d6efd;
    stroke-width: 4;
    stroke-linecap: round;
    stroke-dasharray: 0;
    stroke-dashoffset: 0;
    transition: stroke-dashoffset 0.3s ease;
}

.progress-percentage {
    position: absolute;
    top: 50%;
    left: 50%;
    transform: translate(-50%, -50%);
    font-size: 1.5rem;
    font-weight: bold;
    color: #0d6efd;
}

.stage-indicators {
    position: relative;
}

.stage-indicator {
    flex: 1;
    text-align: center;
    position: relative;
}

.stage-dot {
    width: 12px;
    height: 12px;
    border-radius: 50%;
    background-color: #dee2e6;
    margin: 0 auto 0.5rem;
    transition: all 0.3s ease;
}

.stage-indicator.active .stage-dot {
    background-color: #0d6efd;
    transform: scale(1.2);
    box-shadow: 0 0 0 4px rgba(13, 110, 253, 0.2);
}

.stage-indicator.completed .stage-dot {
    background-color: #198754;
}

.stage-indicator.completed .stage-dot::after {
    content: '✓';
    color: white;
    font-size: 8px;
    position: absolute;
    top: 50%;
    left: 50%;
    transform: translate(-50%, -50%);
}

.stage-label {
    display: block;
    color: #6c757d;
    font-size: 0.75rem;
}

.stage-indicator.active .stage-label {
    color: #0d6efd;
    font-weight: 600;
}

.stage-indicator.completed .stage-label {
    color: #198754;
}

@media (max-width: 576px) {
    .progress-circle-container {
        width: 100px;
        height: 100px;
    }
    
    .progress-percentage {
        font-size: 1.25rem;
    }
    
    .stage-label {
        font-size: 0.65rem;
    }
}
</style>
`;

// Add CSS to head
if (!document.getElementById('enhanced-loading-css')) {
    const style = document.createElement('div');
    style.id = 'enhanced-loading-css';
    style.innerHTML = enhancedLoadingCSS;
    document.head.appendChild(style);
}

// Make available globally
window.EnhancedMealPlanLoader = EnhancedMealPlanLoader;