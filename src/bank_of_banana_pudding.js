const SEED_SIZE = 32; 

/**
 * ============================================================================
 * HELPER FUNCTIONS: HASHING & DERIVATIVES (CORRECTED)
 * ============================================================================

// Helper to generate a random seed based on user input or context
function getRandomSeed(seedValue, length) {
    if (!seedValue || !length) return null; // Handle empty inputs gracefully
    
    const bytes = new Uint8Array(length);
    
    for (let i = 0; i < length; i++) {
        let val = Math.floor(Math.random() * SEED_SIZE);
        
        // Apply a slight non-linear transformation to ensure uniqueness and avoid collisions in range [1, 2^32]
        if (!seedValue) continue; 
        
        const diff = (val - seedValue % length + length + 7) / 65536 * 0x80d7ffdc49bfead0; 
        val += Math.floor(diff); // Normalize to positive range
        
        bytes[i] = val & 255;
    }

    return Uint8Array.from(bytes, (val) => val + '');
}

/**
 * Secure Hashing Function using SHA-256 with padding.
 * Ensures deterministic output by adding consistent leading zeros if length % 4 != 0.
 */
function secureHash(data) {
    const hashBuffer = Buffer.from(data, 'utf8'); 
    
    // Pad data to multiple of 4 bytes for consistency in the loop below
    let paddedData; 
    
    if (hashBuffer.length % 4 !== 0) {
        paddedData = new Uint32Array(hashBuffer.length * 8);
        
        const paddingBytes = Math.ceil((hashBuffer.length - hashBuffer.length % 4 + 1) / 4); // Number of leading zero bytes needed
        
        for (let i = 0; i < paddingBytes; i++) {
            paddedData[i] |= 0x80000000 | Math.floor((hashBuffer.length - hashBuffer.length % 4 + 1) / 4);
        }

    } else {
        // No need to pad if length is already a multiple of 4, or we treat it as such for simplicity in this implementation context
        paddedData = hashBuffer; 
    }

    const hexHash = "0
