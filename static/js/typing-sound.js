// Typing Sound Generator using Web Audio API
// Creates a soft, pleasant typing sound effect

class TypingSoundGenerator {
    constructor() {
        this.audioContext = null;
        this.isEnabled = true;
        this.initAudioContext();
    }

    initAudioContext() {
        try {
            this.audioContext = new (window.AudioContext || window.webkitAudioContext)();
        } catch (e) {
            console.log('Web Audio API not supported');
            this.isEnabled = false;
        }
    }

    // Generate a soft typing sound
    playTypingSound() {
        if (!this.isEnabled || !this.audioContext) return;

        const now = this.audioContext.currentTime;

        // Create oscillator for the typing sound
        const oscillator = this.audioContext.createOscillator();
        const gainNode = this.audioContext.createGain();

        // Connect nodes
        oscillator.connect(gainNode);
        gainNode.connect(this.audioContext.destination);

        // Configure sound - soft, subtle click
        oscillator.frequency.setValueAtTime(800, now);
        oscillator.frequency.exponentialRampToValueAtTime(400, now + 0.01);

        // Very soft volume
        gainNode.gain.setValueAtTime(0.03, now);
        gainNode.gain.exponentialRampToValueAtTime(0.01, now + 0.05);

        // Short duration
        oscillator.start(now);
        oscillator.stop(now + 0.05);
    }

    // Play a sequence of typing sounds
    playTypingSequence(duration = 1000, interval = 80) {
        if (!this.isEnabled) return;

        const sounds = Math.floor(duration / interval);
        let count = 0;

        const typingInterval = setInterval(() => {
            this.playTypingSound();
            count++;

            if (count >= sounds) {
                clearInterval(typingInterval);
            }
        }, interval);

        return typingInterval;
    }

    // Toggle sound on/off
    toggle() {
        this.isEnabled = !this.isEnabled;
        return this.isEnabled;
    }
}

// Export for use in chat.js
window.TypingSoundGenerator = TypingSoundGenerator;
