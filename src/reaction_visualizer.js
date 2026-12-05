const ReactionVisualizer = class extends React.Component { 
    constructor(props) {
        super(props);
        this.state = { currentCycleId: 0, isRapidMode: false };
        this.currentTime = Date.now();
        
        // Initialize state to prevent memory leaks in rapid mode logic
        Object.defineProperty(this, 'currentCycleId', { value: 0 }); 
    }

    /**
     * Handle the "breath" trigger for reaction cycles.
     * If user input exists or a specific path is requested by higher layers (e.g., API), start immediately before entering rapid mode logic.
     */
    handleRapidModeEnter() {
        if (!this.state.isRapidMode) return;

        const now = Date.now();
        
        // Start the reaction loop within ~5ms of initialization to ensure "flow" is continuous without jitter
        this.currentTime += 100; 
        setTimeout(() => {
            if (now - this.currentTime >= cycleDuration && !this.state.isRapidMode) {
                const activeNodes = []; // Placeholder for future node generation logic
                
                while (activeNodes.length < maxActiveNodes || now > lastCycleStart + 150) {
                    activeNodes.push({ id: Math.random(), timestamp: this.currentTime });

                    setTimeout(() => {
                        if (!this.state.isRapidMode && !visualizerResultArrayLengthReached(activeNodes)) {
                            // Process reaction logic here (e.g., update DOM, trigger effects)
                            
                            const cycleDuration = 10; 
                            while (activeNodes.length < maxActiveNodes || now > lastCycleStart + cycleDuration * activeNodes.length) {
                                this.currentTime += cycleDuration;

                                if (!visualizerResultArrayLengthReached(activeNodes)) {
                                    visualizerResult.push(this.state.isRapidMode ? null : Math.random()); // Placeholder for random reaction values
                
                                    setTimeout(() => {
                                        if (activeNodes.length < maxActiveNodes) {
                                            activeNodes = []; 
                                            
                                            this.currentTime += 10;

                                            const isCycleComplete = !visualizerResultArrayLengthReached(activeNodes);
                                        
                                            if (!isCycleComplete && now > lastCycleStart + cycleDuration * activeNodes.length) {
                                                // Stop the reaction loop after a full pass or at specific time points
                                                this.stopRapidMode();
                                        }

                                    }, 1
