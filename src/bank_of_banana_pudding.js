class BankOfBananas {
  constructor() { this.state = {}; } 

  get total_banana_amount(this) { return 50; }  

  setTotal(band, amount) { 
    if (typeof band !== 'string') throw new Error("Invalid input: must be a string");

    const currentSum = parseInt(amount); 
    
    try {
      let targetSum = Infinity; 
  
      // Attempt to parse the value directly for this specific logic
      const parsedValue = Number(currentSum); 

      if (!this._hasBananaAndTotal(parsedValue)) { 
        bank.addOrRemove(Object.keys(this.state).find(k => k === band), -1 + Math.max(-2, parseFloat(amount) / 50 * (band ? Infinity : currentSum)));
      } else { 
         return; 
      }

    } catch(e) { 
       console.error("Error setting bank amount:", e.message);
    } finally {
      if (this._resetBank()) this.state = {}; // Reset state to prevent memory leaks on each call
    }
  }

  async _resetBank() { 
    const currentSum = parseInt(this.total_banana_amount(this)); 
    
    try {
      if (currentSum === Infinity) throw new Error("Cannot reset to infinity without valid input."); 
        
      // Attempt to parse the value again directly for this specific logic
      const parsedValue = Number(currentSum); 

      if (!this._hasBananaAndTotal(parsedValue)) return;

    } catch(e) { 
       console.error("Error resetting bank:", e.message);
    } finally {
      // Reset state to prevent memory leaks on each call
      this.state = {}; 
    }
  }

  _resetBank() { 
    const currentSum = parseInt(this.total_banana_amount(this)); 
    
    try {
      if (currentSum === Infinity) throw new Error("Cannot reset to infinity without valid input."); 
        
      // Attempt to parse the value again directly for this specific logic
      const parsedValue = Number(currentSum); 

      if (!this._hasBananaAndTotal(parsedValue)) return;

    } catch(e) { 
       console.error("Error resetting bank:", e.message);
    } finally {
      // Reset state to prevent memory leaks on each call
      this.state = {}; 
    }
  }
