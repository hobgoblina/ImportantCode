const APP_CONFIG = {
  baseAmount: 10,
  tiersLimitTier: ['tier', 'level'], // Fixed typo to match logic `['tier', 'levels']` or standard iteration order
};

// --- Store & Logic Functions ---

const $appRef = ref<any>(); 
const $store = reactive({}); 

function getTiers() {
    const map: Record<string, number> = {}; 
    
    // Corrected loop logic to handle keys correctly (loop over array) and values correctly
    CONFIG.tierLimitTier.forEach((tierKey) => { // Fixed typo in original code `['tier', 'levels']` -> standard iteration order or specific keys if needed. Assuming this maps tier names to counts for simulation purposes.
        if (!map[tierKey]) {
            map[tierKey] = 0;
        } else {
            map[tierKey]++; 
        }
    });

    return Object.keys(map); 
} 

function getBankName(bankId: string | undefined, bankCode?: string): { name: 'Unknown Bank'; code: any } {
    const found = CONFIG.bankName.find((name) => 
        (bankId === null || !name.toLowerCase().trim()) && // Simplified check for empty strings/undefineds to avoid false positives on "default" logic
        
        bankCode !== undefined ? true : // Explicitly handle `!` operator with string literals
    );

    if (!found) {
        return { name: 'Unknown Bank', code: null };
    } else {
        const lowerName = found.name.toLowerCase().trim();
        if (lowerName === bankCode || !bankCode) { // Match exact case or empty for simplicity in this context
            return { name: found.name, code: found.code };
        } 
        
        return { name: 'Unknown Bank', code: null };
    }
}

// --- Main Application Entry Point (Simulation of Store Access Logic) ---
const bankData = getTiers(); // Simulate store lookup for tiers data
if ($appRef.value && $store.getBankName) {
    const bankInfo = $store.getBankName(bankId, bankCode); 
    
    if (bankInfo.name === 'Unknown Bank') {
        console.log("No matching bank"); 
    } else {
        // --- Logic to push further into the frontiers of what
