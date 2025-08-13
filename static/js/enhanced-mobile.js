/**
 * Enhanced Mobile Experience for Cibozer
 * Optimized loading states, touch interactions, and performance
 */

class EnhancedMobileExperience {
    constructor() {
        this.isTouch = 'ontouchstart' in window || navigator.maxTouchPoints > 0;
        this.isMobile = window.innerWidth <= 768;
        this.loadingStates = new Map();
        this.gestureHandlers = new Map();
        this.performanceOptimizations = {
            throttleDelay: 16, // 60fps
            debounceDelay: 300,
            lazyLoadOffset: 100
        };
        
        this.init();
    }
    
    init() {
        this.setupMobileDetection();
        this.enhanceLoadingStates();
        this.setupTouchInteractions();
        this.optimizePerformance();
        this.setupMobileNavigation();
        this.enhanceFormExperience();
        this.setupGestureHandlers();
        this.setupMobileModals();
        this.initializeAccessibility();
    }
    
    setupMobileDetection() {
        // Add mobile classes to body for CSS targeting
        document.body.classList.toggle('is-mobile', this.isMobile);
        document.body.classList.toggle('is-touch', this.isTouch);
        
        // Update on resize (debounced)
        let resizeTimeout;
        window.addEventListener('resize', () => {
            clearTimeout(resizeTimeout);
            resizeTimeout = setTimeout(() => {
                this.isMobile = window.innerWidth <= 768;
                document.body.classList.toggle('is-mobile', this.isMobile);
            }, this.performanceOptimizations.debounceDelay);
        });
        
        console.log('Mobile detection:', { 
            isMobile: this.isMobile, 
            isTouch: this.isTouch,
            userAgent: navigator.userAgent 
        });
    }
    
    enhanceLoadingStates() {
        // Enhanced loading modal for meal plan generation
        this.createMobileLoadingModal();
        
        // Optimize loading for mobile meal plan generation
        const originalGenerateMealPlan = window.generateMealPlan;
        if (originalGenerateMealPlan) {
            window.generateMealPlan = (formData) => {
                this.showMobileLoadingState();
                
                return originalGenerateMealPlan(formData)
                    .then(result => {
                        this.hideMobileLoadingState();
                        return result;
                    })
                    .catch(error => {
                        this.hideMobileLoadingState();
                        this.showMobileError(error);
                        throw error;
                    });
            };
        }
        
        // Enhanced button loading states
        this.setupMobileButtonLoading();
    }
    
    createMobileLoadingModal() {
        const loadingModal = document.createElement('div');
        loadingModal.id = 'mobile-loading-modal';
        loadingModal.className = 'modal fade loading-modal';
        loadingModal.setAttribute('data-bs-backdrop', 'static');
        loadingModal.setAttribute('data-bs-keyboard', 'false');
        
        loadingModal.innerHTML = `
            <div class="modal-dialog modal-dialog-centered">
                <div class="loading-content">
                    <div class="loading-icon">
                        <i class="fas fa-utensils"></i>
                    </div>
                    <div class="loading-title">Creating Your Meal Plan</div>
                    <div class="loading-message" id="mobile-loading-message">
                        Analyzing your preferences...
                    </div>
                    <div class="loading-progress">
                        <div class="loading-progress-bar" id="mobile-progress-bar" style="width: 0%"></div>
                    </div>
                    <div class="loading-tips" id="mobile-loading-tips">
                        💡 Tip: Plan your meals to save time and money!
                    </div>
                </div>
            </div>
        `;
        
        document.body.appendChild(loadingModal);
        
        // Store modal instance
        this.loadingModal = new bootstrap.Modal(loadingModal);
    }
    
    showMobileLoadingState() {
        if (!this.loadingModal) {
            this.createMobileLoadingModal();
        }
        
        // Reset progress
        const progressBar = document.getElementById('mobile-progress-bar');
        const messageEl = document.getElementById('mobile-loading-message');
        const tipsEl = document.getElementById('mobile-loading-tips');
        
        if (progressBar) progressBar.style.width = '0%';
        
        // Show modal
        this.loadingModal.show();
        
        // Start progress animation
        this.animateMobileProgress(progressBar, messageEl, tipsEl);
        
        // Vibrate on mobile (if supported)
        if (navigator.vibrate && this.isMobile) {
            navigator.vibrate(50);
        }
    }
    
    animateMobileProgress(progressBar, messageEl, tipsEl) {
        const messages = [
            'Analyzing your preferences...',
            'Selecting fresh ingredients...',
            'Calculating nutrition...',
            'Creating your personalized plan...',
            'Adding final touches...'
        ];
        
        const tips = [
            '💡 Tip: Plan your meals to save time and money!',
            '🥗 Tip: Add variety with seasonal ingredients!',
            '⏰ Tip: Meal prep on weekends for busy weekdays!',
            '🍎 Tip: Include colorful fruits and vegetables!',
            '💪 Tip: Balance protein, carbs, and healthy fats!'
        ];
        
        let progress = 0;
        let messageIndex = 0;
        let tipIndex = 0;
        
        const progressInterval = setInterval(() => {
            // Simulate realistic progress
            progress += Math.random() * 15 + 5;
            
            if (progress >= 100) {
                progress = 100;
                clearInterval(progressInterval);
            }
            
            // Update progress bar
            if (progressBar) {
                progressBar.style.width = `${progress}%`;
            }
            
            // Update message based on progress
            const newMessageIndex = Math.min(Math.floor(progress / 20), messages.length - 1);
            if (newMessageIndex !== messageIndex && messageEl) {
                messageIndex = newMessageIndex;
                messageEl.textContent = messages[messageIndex];
                
                // Fade effect
                messageEl.style.opacity = '0';
                setTimeout(() => {
                    messageEl.style.opacity = '1';
                }, 150);
            }
            
            // Rotate tips
            if (progress % 25 < 5 && tipsEl) {
                tipIndex = (tipIndex + 1) % tips.length;
                tipsEl.style.opacity = '0';
                setTimeout(() => {
                    tipsEl.textContent = tips[tipIndex];
                    tipsEl.style.opacity = '1';
                }, 150);
            }
        }, 800);
        
        // Store interval for cleanup
        this.progressInterval = progressInterval;
    }
    
    hideMobileLoadingState() {
        if (this.progressInterval) {
            clearInterval(this.progressInterval);
        }
        
        if (this.loadingModal) {
            // Complete progress
            const progressBar = document.getElementById('mobile-progress-bar');
            if (progressBar) {
                progressBar.style.width = '100%';
            }
            
            // Hide after brief delay
            setTimeout(() => {
                this.loadingModal.hide();
            }, 500);
        }
        
        // Success vibration
        if (navigator.vibrate && this.isMobile) {
            navigator.vibrate([50, 100, 50]);
        }
    }
    
    showMobileError(error) {
        const errorMessage = error.message || 'Something went wrong. Please try again.';
        
        // Create mobile-optimized error alert
        const alert = document.createElement('div');
        alert.className = 'alert alert-danger mobile-error-alert';
        alert.style.cssText = `
            position: fixed;
            top: 20px;
            left: 16px;
            right: 16px;
            z-index: 9999;
            border-radius: 12px;
            padding: 16px;
            font-size: 14px;
            line-height: 1.4;
            box-shadow: 0 4px 20px rgba(220, 53, 69, 0.2);
            animation: slideDown 0.3s ease-out;
        `;
        
        alert.innerHTML = `
            <div class="d-flex align-items-center">
                <i class="fas fa-exclamation-triangle me-2"></i>
                <div class="flex-grow-1">${errorMessage}</div>
                <button type="button" class="btn-close btn-close-white ms-2" aria-label="Close"></button>
            </div>
        `;
        
        document.body.appendChild(alert);
        
        // Auto remove after 5 seconds
        setTimeout(() => {
            alert.style.animation = 'slideUp 0.3s ease-out forwards';
            setTimeout(() => alert.remove(), 300);
        }, 5000);
        
        // Manual close
        alert.querySelector('.btn-close').addEventListener('click', () => {
            alert.style.animation = 'slideUp 0.3s ease-out forwards';
            setTimeout(() => alert.remove(), 300);
        });
        
        // Error vibration
        if (navigator.vibrate && this.isMobile) {
            navigator.vibrate([100, 50, 100, 50, 100]);
        }
    }
    
    setupMobileButtonLoading() {
        document.addEventListener('click', (e) => {
            const button = e.target.closest('.btn[data-mobile-loading]');
            if (!button || button.disabled) return;
            
            const loadingText = button.dataset.mobileLoading || 'Loading...';
            const originalHtml = button.innerHTML;
            
            // Set loading state
            button.disabled = true;
            button.dataset.originalHtml = originalHtml;
            button.innerHTML = `
                <span class="mobile-spinner"></span>
                <span class="ms-2">${loadingText}</span>
            `;
            
            // Auto-restore after timeout (safety)
            setTimeout(() => {
                if (button.disabled && button.dataset.originalHtml) {
                    button.disabled = false;
                    button.innerHTML = button.dataset.originalHtml;
                }
            }, 30000);
        });
    }
    
    setupTouchInteractions() {
        if (!this.isTouch) return;
        
        // Enhanced touch feedback
        document.addEventListener('touchstart', (e) => {
            const touchTarget = e.target.closest('.btn, .card, .nav-link, [data-touch-feedback]');
            if (touchTarget) {
                touchTarget.classList.add('touch-active');
            }
        });
        
        document.addEventListener('touchend', (e) => {
            const touchTarget = e.target.closest('.btn, .card, .nav-link, [data-touch-feedback]');
            if (touchTarget) {
                setTimeout(() => {
                    touchTarget.classList.remove('touch-active');
                }, 150);
            }
        });
        
        // Prevent double-tap zoom on buttons
        document.addEventListener('touchend', (e) => {
            if (e.target.closest('.btn, .form-control, .form-select')) {
                e.preventDefault();
            }
        });
        
        // Enhanced pull-to-refresh (if supported)
        this.setupPullToRefresh();
    }
    
    setupPullToRefresh() {
        if (!this.isMobile) return;
        
        let startY = 0;
        let pullDistance = 0;
        const threshold = 80;
        
        document.addEventListener('touchstart', (e) => {
            if (window.scrollY === 0) {
                startY = e.touches[0].clientY;
            }
        });
        
        document.addEventListener('touchmove', (e) => {
            if (window.scrollY === 0 && startY > 0) {
                pullDistance = e.touches[0].clientY - startY;
                
                if (pullDistance > 0) {
                    e.preventDefault();
                    
                    // Visual feedback
                    const opacity = Math.min(pullDistance / threshold, 1);
                    document.body.style.transform = `translateY(${Math.min(pullDistance * 0.3, 30)}px)`;
                    document.body.style.opacity = 1 - (opacity * 0.1);
                }
            }
        });
        
        document.addEventListener('touchend', () => {
            if (pullDistance > threshold) {
                // Trigger refresh
                this.showMobileRefresh();
                setTimeout(() => {
                    window.location.reload();
                }, 1000);
            }
            
            // Reset
            document.body.style.transform = '';
            document.body.style.opacity = '';
            startY = 0;
            pullDistance = 0;
        });
    }
    
    showMobileRefresh() {
        const refreshIcon = document.createElement('div');
        refreshIcon.style.cssText = `
            position: fixed;
            top: 20px;
            left: 50%;
            transform: translateX(-50%);
            background: var(--primary-color);
            color: white;
            padding: 12px 20px;
            border-radius: 20px;
            font-size: 14px;
            z-index: 9999;
            animation: slideDown 0.3s ease-out;
        `;
        refreshIcon.innerHTML = '<i class="fas fa-sync-alt fa-spin me-2"></i>Refreshing...';
        
        document.body.appendChild(refreshIcon);
        
        setTimeout(() => refreshIcon.remove(), 1500);
    }
    
    optimizePerformance() {
        // Lazy load images
        this.setupLazyLoading();
        
        // Optimize scroll performance
        this.optimizeScrolling();
        
        // Reduce animations on low-power devices
        this.optimizeAnimations();
        
        // Preload critical resources
        this.preloadCriticalResources();
    }
    
    setupLazyLoading() {
        const images = document.querySelectorAll('img[data-src]');
        
        const imageObserver = new IntersectionObserver((entries) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    const img = entry.target;
                    img.src = img.dataset.src;
                    img.classList.remove('lazy-loading');
                    imageObserver.unobserve(img);
                }
            });
        }, {
            rootMargin: `${this.performanceOptimizations.lazyLoadOffset}px`
        });
        
        images.forEach(img => {
            img.classList.add('lazy-loading');
            imageObserver.observe(img);
        });
    }
    
    optimizeScrolling() {
        // Use passive listeners for better scroll performance
        const scrollElements = document.querySelectorAll('.modal-body, .table-responsive, [data-scroll]');
        
        scrollElements.forEach(element => {
            element.addEventListener('scroll', this.throttle(() => {
                // Custom scroll handling
            }, this.performanceOptimizations.throttleDelay), { passive: true });
        });
    }
    
    optimizeAnimations() {
        // Reduce animations on slower devices
        const isLowPerformance = navigator.hardwareConcurrency <= 2 || 
                                 navigator.deviceMemory <= 2 ||
                                 window.matchMedia('(prefers-reduced-motion: reduce)').matches;
        
        if (isLowPerformance) {
            document.body.classList.add('reduced-animations');
        }
    }
    
    preloadCriticalResources() {
        // Preload fonts
        const fonts = [
            'https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap'
        ];
        
        fonts.forEach(font => {
            const link = document.createElement('link');
            link.rel = 'preload';
            link.as = 'style';
            link.href = font;
            document.head.appendChild(link);
        });
    }
    
    setupMobileNavigation() {
        const navbar = document.querySelector('.navbar');
        if (!navbar) return;
        
        // Auto-hide navigation on scroll down
        let lastScrollY = window.scrollY;
        
        window.addEventListener('scroll', this.throttle(() => {
            const currentScrollY = window.scrollY;
            
            if (currentScrollY > lastScrollY && currentScrollY > 100) {
                navbar.classList.add('navbar-hidden');
            } else {
                navbar.classList.remove('navbar-hidden');
            }
            
            lastScrollY = currentScrollY;
        }, this.performanceOptimizations.throttleDelay), { passive: true });
        
        // Close mobile menu on outside click
        document.addEventListener('click', (e) => {
            const navbarCollapse = document.querySelector('.navbar-collapse.show');
            const navbarToggler = document.querySelector('.navbar-toggler');
            
            if (navbarCollapse && !navbar.contains(e.target)) {
                const bsCollapse = new bootstrap.Collapse(navbarCollapse);
                bsCollapse.hide();
            }
        });
    }
    
    enhanceFormExperience() {
        // Auto-focus first input on mobile (careful with virtual keyboard)
        if (this.isMobile) {
            const forms = document.querySelectorAll('form');
            forms.forEach(form => {
                const firstInput = form.querySelector('input:not([type="hidden"]), select, textarea');
                if (firstInput && !firstInput.hasAttribute('autofocus')) {
                    // Only auto-focus if user hasn't interacted yet
                    setTimeout(() => {
                        if (document.documentElement.scrollTop === 0) {
                            firstInput.focus();
                        }
                    }, 500);
                }
            });
        }
        
        // Enhanced form validation feedback
        this.setupMobileFormValidation();
        
        // Smart input type detection
        this.enhanceInputTypes();
    }
    
    setupMobileFormValidation() {
        document.addEventListener('invalid', (e) => {
            e.preventDefault();
            
            const input = e.target;
            const errorMessage = input.validationMessage;
            
            // Show mobile-friendly error
            this.showFieldError(input, errorMessage);
            
            // Scroll to error
            input.scrollIntoView({ 
                behavior: 'smooth', 
                block: 'center' 
            });
        }, true);
        
        // Real-time validation
        document.addEventListener('input', (e) => {
            const input = e.target;
            if (input.checkValidity()) {
                this.clearFieldError(input);
            }
        });
    }
    
    showFieldError(input, message) {
        this.clearFieldError(input);
        
        const errorDiv = document.createElement('div');
        errorDiv.className = 'mobile-field-error';
        errorDiv.textContent = message;
        errorDiv.style.cssText = `
            color: #dc3545;
            font-size: 12px;
            margin-top: 4px;
            padding: 4px 8px;
            background: rgba(220, 53, 69, 0.1);
            border-radius: 4px;
            animation: slideDown 0.2s ease-out;
        `;
        
        input.parentNode.appendChild(errorDiv);
        input.classList.add('is-invalid');
        
        // Vibrate for error feedback
        if (navigator.vibrate && this.isMobile) {
            navigator.vibrate(100);
        }
    }
    
    clearFieldError(input) {
        const existingError = input.parentNode.querySelector('.mobile-field-error');
        if (existingError) {
            existingError.remove();
        }
        input.classList.remove('is-invalid');
        input.classList.add('is-valid');
    }
    
    enhanceInputTypes() {
        // Automatically enhance input types for mobile
        const inputs = document.querySelectorAll('input[type="text"]');
        
        inputs.forEach(input => {
            const name = input.name.toLowerCase();
            const placeholder = input.placeholder.toLowerCase();
            
            // Email detection
            if (name.includes('email') || placeholder.includes('email')) {
                input.type = 'email';
                input.inputMode = 'email';
            }
            
            // Phone detection
            if (name.includes('phone') || name.includes('tel') || placeholder.includes('phone')) {
                input.type = 'tel';
                input.inputMode = 'tel';
            }
            
            // Number detection
            if (name.includes('age') || name.includes('weight') || name.includes('height') || 
                placeholder.includes('number') || placeholder.includes('calories')) {
                input.type = 'number';
                input.inputMode = 'numeric';
            }
        });
    }
    
    setupGestureHandlers() {
        if (!this.isTouch) return;
        
        // Swipe gestures for meal plan navigation
        this.setupSwipeNavigation();
        
        // Pinch-to-zoom for images
        this.setupPinchZoom();
    }
    
    setupSwipeNavigation() {
        const mealCards = document.querySelectorAll('.meal-card, [data-swipe-nav]');
        
        mealCards.forEach(card => {
            let startX = 0;
            let startY = 0;
            let distX = 0;
            let distY = 0;
            
            card.addEventListener('touchstart', (e) => {
                startX = e.touches[0].clientX;
                startY = e.touches[0].clientY;
            }, { passive: true });
            
            card.addEventListener('touchmove', (e) => {
                distX = e.touches[0].clientX - startX;
                distY = e.touches[0].clientY - startY;
                
                // Prevent scroll if horizontal swipe
                if (Math.abs(distX) > Math.abs(distY) && Math.abs(distX) > 10) {
                    e.preventDefault();
                }
            });
            
            card.addEventListener('touchend', () => {
                const threshold = 50;
                
                if (Math.abs(distX) > threshold && Math.abs(distX) > Math.abs(distY)) {
                    if (distX > 0) {
                        this.onSwipeRight(card);
                    } else {
                        this.onSwipeLeft(card);
                    }
                }
                
                // Reset
                distX = 0;
                distY = 0;
            });
        });
    }
    
    onSwipeRight(element) {
        // Navigate to previous meal or show actions
        const event = new CustomEvent('mobileSwipeRight', { detail: { element } });
        document.dispatchEvent(event);
    }
    
    onSwipeLeft(element) {
        // Navigate to next meal or show actions
        const event = new CustomEvent('mobileSwipeLeft', { detail: { element } });
        document.dispatchEvent(event);
    }
    
    setupPinchZoom() {
        const images = document.querySelectorAll('img[data-zoomable]');
        
        images.forEach(img => {
            let scale = 1;
            let initialDistance = 0;
            
            img.addEventListener('touchstart', (e) => {
                if (e.touches.length === 2) {
                    e.preventDefault();
                    initialDistance = this.getDistance(e.touches[0], e.touches[1]);
                }
            });
            
            img.addEventListener('touchmove', (e) => {
                if (e.touches.length === 2) {
                    e.preventDefault();
                    const currentDistance = this.getDistance(e.touches[0], e.touches[1]);
                    scale = currentDistance / initialDistance;
                    img.style.transform = `scale(${Math.min(Math.max(scale, 0.5), 3)})`;
                }
            });
            
            img.addEventListener('touchend', () => {
                // Reset or snap to reasonable scale
                if (scale < 0.8 || scale > 2.5) {
                    img.style.transform = 'scale(1)';
                    img.style.transition = 'transform 0.3s ease';
                    setTimeout(() => {
                        img.style.transition = '';
                    }, 300);
                }
                scale = 1;
            });
        });
    }
    
    setupMobileModals() {
        // Enhance modal behavior for mobile
        document.addEventListener('show.bs.modal', (e) => {
            if (this.isMobile) {
                // Prevent body scroll
                document.body.style.overflow = 'hidden';
                
                // Add mobile-specific classes
                e.target.classList.add('mobile-modal');
            }
        });
        
        document.addEventListener('hidden.bs.modal', (e) => {
            if (this.isMobile) {
                // Restore body scroll
                document.body.style.overflow = '';
                
                // Remove mobile-specific classes
                e.target.classList.remove('mobile-modal');
            }
        });
    }
    
    initializeAccessibility() {
        // Enhanced accessibility for mobile
        
        // Announce dynamic content changes
        this.setupLiveRegions();
        
        // Improve focus management
        this.improveFocusManagement();
        
        // Add voice commands (if supported)
        this.setupVoiceCommands();
    }
    
    setupLiveRegions() {
        // Create live region for announcements
        const liveRegion = document.createElement('div');
        liveRegion.setAttribute('aria-live', 'polite');
        liveRegion.setAttribute('aria-atomic', 'true');
        liveRegion.className = 'sr-only';
        liveRegion.id = 'mobile-live-region';
        document.body.appendChild(liveRegion);
        
        // Announce meal plan completion
        document.addEventListener('mealPlanGenerated', () => {
            liveRegion.textContent = 'Your meal plan has been generated and is ready to view.';
        });
    }
    
    improveFocusManagement() {
        // Better focus indicators for mobile
        document.addEventListener('focusin', (e) => {
            e.target.classList.add('mobile-focused');
        });
        
        document.addEventListener('focusout', (e) => {
            e.target.classList.remove('mobile-focused');
        });
        
        // Skip to content link for screen readers
        if (!document.querySelector('#skip-to-content')) {
            const skipLink = document.createElement('a');
            skipLink.id = 'skip-to-content';
            skipLink.href = '#main-content';
            skipLink.textContent = 'Skip to main content';
            skipLink.className = 'sr-only sr-only-focusable';
            document.body.insertBefore(skipLink, document.body.firstChild);
        }
    }
    
    setupVoiceCommands() {
        if (!('webkitSpeechRecognition' in window)) return;
        
        const recognition = new webkitSpeechRecognition();
        recognition.continuous = false;
        recognition.interimResults = false;
        recognition.lang = 'en-US';
        
        // Voice commands for meal planning
        recognition.onresult = (event) => {
            const command = event.results[0][0].transcript.toLowerCase();
            
            if (command.includes('generate meal plan')) {
                const generateBtn = document.querySelector('button[type="submit"]');
                if (generateBtn) generateBtn.click();
            } else if (command.includes('clear form')) {
                const form = document.querySelector('form');
                if (form) form.reset();
            }
        };
        
        // Add voice command button (optional)
        if (this.isMobile) {
            this.addVoiceCommandButton(recognition);
        }
    }
    
    addVoiceCommandButton(recognition) {
        const voiceBtn = document.createElement('button');
        voiceBtn.type = 'button';
        voiceBtn.className = 'btn btn-outline-secondary btn-sm voice-command-btn';
        voiceBtn.innerHTML = '<i class="fas fa-microphone"></i>';
        voiceBtn.title = 'Voice commands';
        
        voiceBtn.addEventListener('click', () => {
            recognition.start();
            voiceBtn.innerHTML = '<i class="fas fa-microphone text-danger"></i>';
            
            setTimeout(() => {
                voiceBtn.innerHTML = '<i class="fas fa-microphone"></i>';
            }, 3000);
        });
        
        // Add to form if it exists
        const form = document.querySelector('.meal-plan-form');
        if (form) {
            const buttonContainer = form.querySelector('.d-grid') || form;
            buttonContainer.appendChild(voiceBtn);
        }
    }
    
    // Utility methods
    throttle(func, delay) {
        let timeoutId;
        let lastExecTime = 0;
        return function (...args) {
            const currentTime = Date.now();
            
            if (currentTime - lastExecTime > delay) {
                func.apply(this, args);
                lastExecTime = currentTime;
            } else {
                clearTimeout(timeoutId);
                timeoutId = setTimeout(() => {
                    func.apply(this, args);
                    lastExecTime = Date.now();
                }, delay - (currentTime - lastExecTime));
            }
        };
    }
    
    debounce(func, delay) {
        let timeoutId;
        return function (...args) {
            clearTimeout(timeoutId);
            timeoutId = setTimeout(() => func.apply(this, args), delay);
        };
    }
    
    getDistance(touch1, touch2) {
        const dx = touch1.clientX - touch2.clientX;
        const dy = touch1.clientY - touch2.clientY;
        return Math.sqrt(dx * dx + dy * dy);
    }
}

// Add required CSS animations
const mobileAnimations = `
    <style>
    @keyframes slideDown {
        from { transform: translateY(-100%); opacity: 0; }
        to { transform: translateY(0); opacity: 1; }
    }
    
    @keyframes slideUp {
        from { transform: translateY(0); opacity: 1; }
        to { transform: translateY(-100%); opacity: 0; }
    }
    
    .mobile-spinner {
        display: inline-block;
        width: 14px;
        height: 14px;
        border: 2px solid transparent;
        border-top: 2px solid currentColor;
        border-radius: 50%;
        animation: mobile-spin 1s linear infinite;
    }
    
    .touch-active {
        transform: scale(0.98);
        opacity: 0.8;
        transition: all 0.1s ease;
    }
    
    .navbar-hidden {
        transform: translateY(-100%);
        transition: transform 0.3s ease;
    }
    
    .mobile-focused {
        outline: 3px solid var(--primary-color);
        outline-offset: 2px;
    }
    
    .reduced-animations * {
        animation-duration: 0.1s !important;
        transition-duration: 0.1s !important;
    }
    
    .voice-command-btn {
        position: fixed;
        bottom: 20px;
        right: 20px;
        border-radius: 50%;
        width: 56px;
        height: 56px;
        z-index: 1000;
        box-shadow: 0 4px 20px rgba(0,0,0,0.15);
    }
    
    @media (max-width: 767.98px) {
        .mobile-modal .modal-dialog {
            margin: 0;
            max-width: 100%;
            height: 100%;
        }
        
        .mobile-modal .modal-content {
            height: 100%;
            border-radius: 0;
        }
    }
    </style>
`;

// Initialize when DOM is ready
document.addEventListener('DOMContentLoaded', () => {
    // Add animations
    document.head.insertAdjacentHTML('beforeend', mobileAnimations);
    
    // Add mobile conversion styles
    document.head.insertAdjacentHTML('beforeend', mobileConversionStyles);
    
    // Initialize mobile experience
    window.mobileExperience = new EnhancedMobileExperience();
    
    // Initialize mobile conversion optimizations
    window.mobileConversionOpt = new MobileConversionOptimizations();
    
    console.log('Enhanced mobile experience and conversion optimizations initialized');
});

/**
 * Mobile Conversion Optimization for SPRINT 2: Conversion Machine
 * Specialized conversion features for mobile users
 */
class MobileConversionOptimizations {
    constructor() {
        this.isMobile = window.innerWidth <= 768;
        this.conversionEvents = new Map();
        this.swipeGestureThreshold = 100;
        this.exitIntentTriggered = false;
        
        if (this.isMobile) {
            this.init();
        }
    }
    
    init() {
        this.setupSwipeToUpgrade();
        this.setupMobileUpgradePrompts();
        this.setupExitIntentCapture();
        this.setupFeatureGatingIndicators();
        this.setupMobileCheckoutOptimizations();
        this.trackConversionEvents();
        this.setupHapticFeedback();
    }
    
    setupSwipeToUpgrade() {
        // Add swipe gesture for quick upgrade access
        let touchStartX = 0;
        let touchStartY = 0;
        
        document.addEventListener('touchstart', (e) => {
            touchStartX = e.touches[0].clientX;
            touchStartY = e.touches[0].clientY;
        }, { passive: true });
        
        document.addEventListener('touchend', (e) => {
            const touchEndX = e.changedTouches[0].clientX;
            const touchEndY = e.changedTouches[0].clientY;
            
            const deltaX = touchEndX - touchStartX;
            const deltaY = touchEndY - touchStartY;
            
            // Swipe left from right edge to access upgrade
            if (touchStartX > window.innerWidth - 50 && 
                deltaX < -this.swipeGestureThreshold && 
                Math.abs(deltaY) < 50) {
                
                this.showQuickUpgradePanel();
            }
        });
    }
    
    showQuickUpgradePanel() {
        if (document.querySelector('#quick-upgrade-panel')) return;
        
        const panel = document.createElement('div');
        panel.id = 'quick-upgrade-panel';
        panel.className = 'mobile-quick-upgrade-panel';
        panel.style.cssText = `
            position: fixed;
            top: 0;
            right: 0;
            width: 280px;
            height: 100%;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 20px;
            z-index: 9999;
            transform: translateX(100%);
            transition: transform 0.3s ease;
            box-shadow: -5px 0 20px rgba(0,0,0,0.3);
        `;
        
        panel.innerHTML = `
            <div class="panel-header">
                <button class="close-panel" style="background: none; border: none; color: white; font-size: 24px; float: right;">&times;</button>
                <h3 style="margin-top: 0;">⚡ Quick Upgrade</h3>
            </div>
            <div class="panel-content">
                <div class="upgrade-benefit">
                    <i class="fas fa-infinity"></i>
                    <span>Unlimited Meal Plans</span>
                </div>
                <div class="upgrade-benefit">
                    <i class="fas fa-file-pdf"></i>
                    <span>PDF Export</span>
                </div>
                <div class="upgrade-benefit">
                    <i class="fas fa-video"></i>
                    <span>Video Generation</span>
                </div>
                <div class="upgrade-benefit">
                    <i class="fas fa-users"></i>
                    <span>Family Planning</span>
                </div>
                
                <div class="pricing-quick" style="margin: 20px 0;">
                    <div class="price-option pro-quick" data-tier="pro">
                        <h4>Pro - $9.99/mo</h4>
                        <p>Everything you need</p>
                    </div>
                    <div class="price-option premium-quick" data-tier="premium">
                        <h4>Premium - $19.99/mo</h4>
                        <p>All features included</p>
                    </div>
                </div>
                
                <button class="btn-upgrade-quick" data-tier="pro">
                    <i class="fas fa-rocket"></i> Upgrade to Pro
                </button>
            </div>
        `;
        
        document.body.appendChild(panel);
        
        // Animate in
        setTimeout(() => {
            panel.style.transform = 'translateX(0)';
        }, 50);
        
        // Add event listeners
        panel.querySelector('.close-panel').addEventListener('click', () => {
            this.hideQuickUpgradePanel(panel);
        });
        
        panel.querySelectorAll('.price-option').forEach(option => {
            option.addEventListener('click', () => {
                const tier = option.dataset.tier;
                panel.querySelector('.btn-upgrade-quick').dataset.tier = tier;
                panel.querySelector('.btn-upgrade-quick').innerHTML = 
                    `<i class="fas fa-rocket"></i> Upgrade to ${tier === 'pro' ? 'Pro' : 'Premium'}`;
                
                // Visual selection
                panel.querySelectorAll('.price-option').forEach(p => p.classList.remove('selected'));
                option.classList.add('selected');
            });
        });
        
        panel.querySelector('.btn-upgrade-quick').addEventListener('click', (e) => {
            const tier = e.target.dataset.tier;
            this.triggerMobileUpgrade(tier);
            this.hideQuickUpgradePanel(panel);
        });
        
        // Track event
        this.trackConversionEvent('quick_upgrade_panel_shown', { trigger: 'swipe_gesture' });
        
        // Haptic feedback
        if (navigator.vibrate) {
            navigator.vibrate([50, 100, 50]);
        }
    }
    
    hideQuickUpgradePanel(panel) {
        panel.style.transform = 'translateX(100%)';
        setTimeout(() => panel.remove(), 300);
    }
    
    setupMobileUpgradePrompts() {
        // Context-aware upgrade prompts
        this.setupSmartUpgradePrompts();
        this.setupCreditWarningPrompts();
        this.setupFeatureGatePrompts();
    }
    
    setupSmartUpgradePrompts() {
        // Show upgrade prompt after 2nd meal plan
        document.addEventListener('mealPlanGenerated', (e) => {
            const planCount = e.detail.totalPlans || 0;
            
            if (planCount === 2) {
                setTimeout(() => {
                    this.showSmartUpgradePrompt('second_plan');
                }, 3000);
            }
        });
        
        // Show upgrade prompt when credits are low
        if (window.userCredits <= 1) {
            setTimeout(() => {
                this.showSmartUpgradePrompt('low_credits');
            }, 2000);
        }
    }
    
    showSmartUpgradePrompt(trigger) {
        if (document.querySelector('#smart-upgrade-prompt')) return;
        
        const messages = {
            second_plan: {
                title: "🎉 You're on a roll!",
                message: "You've created 2 meal plans. Upgrade for unlimited planning!",
                urgency: "Limited time: 20% off your first month"
            },
            low_credits: {
                title: "⚠️ Almost out of credits",
                message: "Don't let meal planning stop. Upgrade for unlimited access!",
                urgency: "Only 1 credit remaining"
            },
            feature_gate: {
                title: "🔓 Unlock this feature",
                message: "PDF export is available with Pro. Upgrade now!",
                urgency: "Join 1000+ meal planning pros"
            }
        };
        
        const config = messages[trigger] || messages.second_plan;
        
        const prompt = document.createElement('div');
        prompt.id = 'smart-upgrade-prompt';
        prompt.className = 'mobile-upgrade-prompt';
        prompt.style.cssText = `
            position: fixed;
            bottom: 20px;
            left: 16px;
            right: 16px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 20px;
            border-radius: 12px;
            z-index: 9998;
            box-shadow: 0 10px 30px rgba(0,0,0,0.3);
            animation: slideUpPrompt 0.5s ease-out;
        `;
        
        prompt.innerHTML = `
            <button class="close-prompt" style="position: absolute; top: 10px; right: 15px; background: none; border: none; color: white; font-size: 20px;">&times;</button>
            <div class="prompt-content">
                <h4 style="margin: 0 0 8px 0; font-size: 18px;">${config.title}</h4>
                <p style="margin: 0 0 12px 0; font-size: 14px; opacity: 0.9;">${config.message}</p>
                <div class="urgency-banner" style="background: rgba(255,255,255,0.2); padding: 6px 12px; border-radius: 6px; font-size: 12px; margin-bottom: 15px;">
                    ${config.urgency}
                </div>
                <div class="prompt-actions" style="display: flex; gap: 10px;">
                    <button class="btn-prompt-upgrade" style="flex: 1; background: white; color: #667eea; border: none; padding: 12px; border-radius: 6px; font-weight: bold;">
                        Upgrade Now
                    </button>
                    <button class="btn-prompt-later" style="background: rgba(255,255,255,0.2); color: white; border: none; padding: 12px 16px; border-radius: 6px;">
                        Later
                    </button>
                </div>
            </div>
        `;
        
        document.body.appendChild(prompt);
        
        // Event listeners
        prompt.querySelector('.close-prompt').addEventListener('click', () => {
            this.hideUpgradePrompt(prompt);
        });
        
        prompt.querySelector('.btn-prompt-upgrade').addEventListener('click', () => {
            this.triggerMobileUpgrade('pro');
            this.hideUpgradePrompt(prompt);
        });
        
        prompt.querySelector('.btn-prompt-later').addEventListener('click', () => {
            this.hideUpgradePrompt(prompt);
            // Show again in 1 hour
            setTimeout(() => {
                if (!this.isUserPremium()) {
                    this.showSmartUpgradePrompt(trigger);
                }
            }, 3600000);
        });
        
        // Auto-hide after 30 seconds
        setTimeout(() => {
            if (prompt.parentNode) {
                this.hideUpgradePrompt(prompt);
            }
        }, 30000);
        
        // Track event
        this.trackConversionEvent('smart_upgrade_prompt_shown', { trigger });
        
        // Haptic feedback
        if (navigator.vibrate) {
            navigator.vibrate(100);
        }
    }
    
    hideUpgradePrompt(prompt) {
        prompt.style.animation = 'slideDownPrompt 0.3s ease-out forwards';
        setTimeout(() => prompt.remove(), 300);
    }
    
    setupExitIntentCapture() {
        // Mobile exit intent detection
        let exitThreshold = 50; // pixels from top
        let exitStartY = 0;
        
        document.addEventListener('touchstart', (e) => {
            exitStartY = e.touches[0].clientY;
        }, { passive: true });
        
        document.addEventListener('touchmove', (e) => {
            const currentY = e.touches[0].clientY;
            const velocity = currentY - exitStartY;
            
            // Fast upward swipe near top of screen
            if (currentY < exitThreshold && velocity < -50 && !this.exitIntentTriggered) {
                this.exitIntentTriggered = true;
                this.showExitIntentOffer();
            }
        }, { passive: true });
        
        // Reset exit intent after some time
        setInterval(() => {
            this.exitIntentTriggered = false;
        }, 60000);
    }
    
    showExitIntentOffer() {
        if (this.isUserPremium() || document.querySelector('#exit-intent-offer')) return;
        
        const offer = document.createElement('div');
        offer.id = 'exit-intent-offer';
        offer.className = 'mobile-exit-intent-offer';
        offer.style.cssText = `
            position: fixed;
            top: 0;
            left: 0;
            right: 0;
            bottom: 0;
            background: rgba(0,0,0,0.8);
            z-index: 9999;
            display: flex;
            align-items: center;
            justify-content: center;
            animation: fadeInOffer 0.3s ease-out;
        `;
        
        offer.innerHTML = `
            <div class="offer-content" style="background: white; margin: 20px; padding: 30px; border-radius: 15px; text-align: center; max-width: 350px;">
                <h2 style="color: #e74c3c; margin-bottom: 15px;">🚨 Wait!</h2>
                <h3 style="margin-bottom: 20px;">Don't leave without your discount!</h3>
                <div class="discount-offer" style="background: linear-gradient(135deg, #e74c3c, #c0392b); color: white; padding: 20px; border-radius: 10px; margin-bottom: 20px;">
                    <h1 style="margin: 0; font-size: 2.5rem;">30% OFF</h1>
                    <p style="margin: 5px 0 0 0;">Your first month of Pro</p>
                </div>
                <p style="margin-bottom: 25px; color: #666;">Get unlimited meal plans, PDF exports, and more!</p>
                <div class="offer-actions" style="display: flex; flex-direction: column; gap: 10px;">
                    <button class="btn-claim-discount" style="background: #e74c3c; color: white; border: none; padding: 15px; border-radius: 8px; font-weight: bold; font-size: 16px;">
                        🎯 Claim 30% Discount
                    </button>
                    <button class="btn-no-thanks" style="background: #95a5a6; color: white; border: none; padding: 12px; border-radius: 8px;">
                        No thanks, I'll pay full price later
                    </button>
                </div>
                <p style="font-size: 12px; color: #999; margin-top: 15px;">This offer expires in 60 seconds</p>
            </div>
        `;
        
        document.body.appendChild(offer);
        
        // Start countdown
        this.startDiscountCountdown(offer);
        
        // Event listeners
        offer.querySelector('.btn-claim-discount').addEventListener('click', () => {
            this.triggerMobileUpgrade('pro', { discount: '30' });
            offer.remove();
        });
        
        offer.querySelector('.btn-no-thanks').addEventListener('click', () => {
            offer.remove();
        });
        
        // Close on background click
        offer.addEventListener('click', (e) => {
            if (e.target === offer) {
                offer.remove();
            }
        });
        
        // Track event
        this.trackConversionEvent('exit_intent_offer_shown', { discount: '30' });
        
        // Haptic feedback
        if (navigator.vibrate) {
            navigator.vibrate([100, 50, 100, 50, 100]);
        }
    }
    
    startDiscountCountdown(offer) {
        let timeLeft = 60;
        const countdownElement = offer.querySelector('p:last-child');
        
        const countdown = setInterval(() => {
            timeLeft--;
            countdownElement.textContent = `This offer expires in ${timeLeft} seconds`;
            
            if (timeLeft <= 0) {
                clearInterval(countdown);
                offer.remove();
            }
            
            // Add urgency styling when time is low
            if (timeLeft <= 10) {
                countdownElement.style.color = '#e74c3c';
                countdownElement.style.fontWeight = 'bold';
                countdownElement.style.animation = 'pulse 1s infinite';
            }
        }, 1000);
    }
    
    setupFeatureGatingIndicators() {
        // Add visual indicators for gated features
        const gatedFeatures = document.querySelectorAll('[data-feature-gate]');
        
        gatedFeatures.forEach(feature => {
            if (!this.isUserPremium()) {
                this.addMobileFeatureGateIndicator(feature);
            }
        });
    }
    
    addMobileFeatureGateIndicator(element) {
        const indicator = document.createElement('div');
        indicator.className = 'mobile-feature-gate-indicator';
        indicator.style.cssText = `
            position: absolute;
            top: -5px;
            right: -5px;
            background: linear-gradient(135deg, #FFD700, #FFA500);
            color: white;
            padding: 4px 8px;
            border-radius: 12px;
            font-size: 10px;
            font-weight: bold;
            z-index: 10;
            box-shadow: 0 2px 8px rgba(255, 165, 0, 0.3);
            animation: glow 2s infinite;
        `;
        indicator.textContent = 'PRO';
        
        // Make parent relative if not already
        if (getComputedStyle(element).position === 'static') {
            element.style.position = 'relative';
        }
        
        element.appendChild(indicator);
        
        // Add click handler for upgrade
        element.addEventListener('click', (e) => {
            e.preventDefault();
            this.showFeatureGateUpgradePrompt(element.dataset.featureGate);
        });
    }
    
    setupMobileCheckoutOptimizations() {
        // Optimize checkout experience for mobile
        this.optimizePaymentForms();
        this.addMobilePaymentMethods();
        this.setupCheckoutAnalytics();
    }
    
    optimizePaymentForms() {
        const paymentForms = document.querySelectorAll('form[data-payment-form]');
        
        paymentForms.forEach(form => {
            // Add mobile-specific styling
            form.style.padding = '20px';
            form.style.background = 'white';
            form.style.borderRadius = '12px';
            
            // Optimize input fields for mobile
            const inputs = form.querySelectorAll('input');
            inputs.forEach(input => {
                input.style.padding = '15px';
                input.style.fontSize = '16px'; // Prevents zoom on iOS
                input.style.borderRadius = '8px';
                
                // Add input mode for numeric fields
                if (input.type === 'text' && (input.name.includes('card') || input.name.includes('cvv'))) {
                    input.inputMode = 'numeric';
                }
            });
        });
    }
    
    triggerMobileUpgrade(tier, options = {}) {
        // Track conversion attempt
        this.trackConversionEvent('upgrade_triggered', { 
            tier, 
            source: 'mobile_optimization',
            ...options 
        });
        
        // Redirect to checkout with mobile optimizations
        const checkoutUrl = `/payment/checkout?tier=${tier}&mobile=1`;
        if (options.discount) {
            checkoutUrl += `&discount=${options.discount}`;
        }
        
        window.location.href = checkoutUrl;
        
        // Haptic feedback
        if (navigator.vibrate) {
            navigator.vibrate(50);
        }
    }
    
    trackConversionEvent(event, data = {}) {
        // Store locally for analytics
        this.conversionEvents.set(Date.now(), { event, data, timestamp: new Date().toISOString() });
        
        // Send to analytics API
        if (typeof fetch !== 'undefined') {
            fetch('/api/analytics/track', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    event: `mobile_${event}`,
                    data: {
                        ...data,
                        user_agent: navigator.userAgent,
                        screen_width: window.screen.width,
                        screen_height: window.screen.height,
                        device_pixel_ratio: window.devicePixelRatio
                    },
                    page: window.location.pathname
                })
            }).catch(err => console.warn('Analytics tracking failed:', err));
        }
        
        console.log('Mobile conversion event tracked:', event, data);
    }
    
    setupHapticFeedback() {
        // Add haptic feedback for conversion actions
        const upgradeButtons = document.querySelectorAll('[data-upgrade-action]');
        
        upgradeButtons.forEach(button => {
            button.addEventListener('click', () => {
                if (navigator.vibrate) {
                    navigator.vibrate(50);
                }
            });
        });
    }
    
    isUserPremium() {
        // Check if user is already premium
        return document.body.dataset.userTier === 'premium' || 
               document.body.dataset.userTier === 'pro';
    }
}

// Additional CSS for mobile conversion features
const mobileConversionStyles = `
    <style>
    @keyframes slideUpPrompt {
        from { transform: translateY(100%); opacity: 0; }
        to { transform: translateY(0); opacity: 1; }
    }
    
    @keyframes slideDownPrompt {
        from { transform: translateY(0); opacity: 1; }
        to { transform: translateY(100%); opacity: 0; }
    }
    
    @keyframes fadeInOffer {
        from { opacity: 0; }
        to { opacity: 1; }
    }
    
    @keyframes glow {
        0%, 100% { box-shadow: 0 2px 8px rgba(255, 165, 0, 0.3); }
        50% { box-shadow: 0 4px 16px rgba(255, 165, 0, 0.6); }
    }
    
    @keyframes pulse {
        0%, 100% { transform: scale(1); }
        50% { transform: scale(1.05); }
    }
    
    .mobile-quick-upgrade-panel .upgrade-benefit {
        display: flex;
        align-items: center;
        margin-bottom: 12px;
        font-size: 14px;
    }
    
    .mobile-quick-upgrade-panel .upgrade-benefit i {
        margin-right: 10px;
        width: 20px;
    }
    
    .mobile-quick-upgrade-panel .price-option {
        background: rgba(255,255,255,0.2);
        padding: 12px;
        border-radius: 8px;
        margin-bottom: 8px;
        cursor: pointer;
        transition: background 0.3s;
    }
    
    .mobile-quick-upgrade-panel .price-option:hover,
    .mobile-quick-upgrade-panel .price-option.selected {
        background: rgba(255,255,255,0.3);
    }
    
    .mobile-quick-upgrade-panel .btn-upgrade-quick {
        width: 100%;
        background: white;
        color: #667eea;
        border: none;
        padding: 15px;
        border-radius: 8px;
        font-weight: bold;
        margin-top: 15px;
    }
    
    .mobile-feature-gate-indicator {
        pointer-events: none;
    }
    
    @media (max-width: 767.98px) {
        .mobile-upgrade-prompt {
            margin: 0 !important;
            border-radius: 12px 12px 0 0 !important;
        }
        
        .mobile-exit-intent-offer .offer-content {
            margin: 10px !important;
            padding: 20px !important;
        }
    }
    </style>
`;

// Export for global access
window.EnhancedMobileExperience = EnhancedMobileExperience;
window.MobileConversionOptimizations = MobileConversionOptimizations;