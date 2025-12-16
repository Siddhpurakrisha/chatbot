// CampusMate Chat Functionality with Enhanced Animations

const chatMessages = document.getElementById('chatMessages');
const chatInput = document.getElementById('chatInput');
const sendBtn = document.getElementById('sendBtn');
const typingIndicator = document.getElementById('typingIndicator');
const suggestionsContainer = document.getElementById('suggestions');
const voiceBtn = document.getElementById('voiceBtn');
const minimizeBtn = document.getElementById('minimizeBtn');
const floatingChat = document.getElementById('floatingChat');

let recognition;
let isListening = false;

// Initialize typing sound generator
const typingSound = new TypingSoundGenerator();
let currentTypingInterval = null;

// Initialize Speech Recognition
if ('webkitSpeechRecognition' in window || 'SpeechRecognition' in window) {
    const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
    recognition = new SpeechRecognition();
    recognition.continuous = false;
    recognition.interimResults = false;
    recognition.lang = 'en-US';

    recognition.onresult = (event) => {
        const transcript = event.results[0][0].transcript;
        chatInput.value = transcript;
        sendMessage();
    };

    recognition.onerror = (event) => {
        console.error('Speech recognition error:', event.error);
        isListening = false;
        voiceBtn.textContent = '🎤';
    };

    recognition.onend = () => {
        isListening = false;
        voiceBtn.textContent = '🎤';
    };
}

// Voice Input
voiceBtn?.addEventListener('click', () => {
    if (!recognition) {
        alert('Speech recognition is not supported in your browser.');
        return;
    }

    if (isListening) {
        recognition.stop();
        isListening = false;
        voiceBtn.textContent = '🎤';
    } else {
        recognition.start();
        isListening = true;
        voiceBtn.textContent = '🔴';
    }
});

// Text to Speech
function speak(text) {
    if ('speechSynthesis' in window) {
        // Remove emojis for better speech
        const cleanText = text.replace(/[\u{1F300}-\u{1F9FF}]/gu, '');
        const utterance = new SpeechSynthesisUtterance(cleanText);
        utterance.rate = 1;
        utterance.pitch = 1;
        utterance.volume = 0.8;
        speechSynthesis.speak(utterance);
    }
}

// Send Message with enhanced animations
async function sendMessage() {
    const message = chatInput.value.trim();
    if (!message) return;

    // Disable input while processing
    chatInput.disabled = true;
    sendBtn.disabled = true;

    // Add user message to chat with animation
    addMessage(message, 'user');
    chatInput.value = '';
    suggestionsContainer.innerHTML = '';

    // Show typing indicator with sound
    typingIndicator.style.display = 'flex';

    // Start typing sound
    currentTypingInterval = typingSound.playTypingSequence(1500, 100);

    try {
        const response = await fetch('/chat', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ message })
        });

        const data = await response.json();

        // Calculate realistic typing delay based on response length
        const responseLength = data.response.length;
        const typingDelay = Math.min(Math.max(responseLength * 15, 1000), 2500);

        // Continue typing sound for realistic duration
        if (currentTypingInterval) {
            clearInterval(currentTypingInterval);
        }
        currentTypingInterval = typingSound.playTypingSequence(typingDelay, 90);

        // Wait for typing animation
        setTimeout(() => {
            // Hide typing indicator
            typingIndicator.style.display = 'none';

            // Add bot response with typewriter effect
            addMessageWithTypewriter(data.response, 'bot');

            // Re-enable input
            chatInput.disabled = false;
            sendBtn.disabled = false;
            chatInput.focus();
        }, typingDelay);

    } catch (error) {
        typingIndicator.style.display = 'none';
        if (currentTypingInterval) {
            clearInterval(currentTypingInterval);
        }
        addMessage('Sorry, I encountered an error. Please try again. 😔', 'bot');

        // Re-enable input
        chatInput.disabled = false;
        sendBtn.disabled = false;
    }
}

// Add Message to Chat (instant)
function addMessage(text, sender) {
    const messageDiv = document.createElement('div');
    messageDiv.className = `message ${sender}-message`;
    messageDiv.style.opacity = '0';
    messageDiv.style.transform = 'translateY(20px)';

    const avatar = document.createElement('div');
    avatar.className = 'message-avatar';
    avatar.textContent = sender === 'bot' ? '🤖' : '👤';

    const content = document.createElement('div');
    content.className = 'message-content';

    const textP = document.createElement('p');
    textP.textContent = text;
    content.appendChild(textP);

    // Add reactions for bot messages
    if (sender === 'bot') {
        const reactions = document.createElement('div');
        reactions.className = 'message-reactions';

        ['👍', '❤️', '😂'].forEach(emoji => {
            const btn = document.createElement('button');
            btn.className = 'reaction-btn';
            btn.textContent = emoji;
            btn.dataset.emoji = emoji;
            btn.addEventListener('click', () => handleReaction(btn));
            reactions.appendChild(btn);
        });

        content.appendChild(reactions);
    }

    messageDiv.appendChild(avatar);
    messageDiv.appendChild(content);
    chatMessages.appendChild(messageDiv);

    // Smooth fade-in animation
    setTimeout(() => {
        messageDiv.style.transition = 'all 0.4s cubic-bezier(0.4, 0, 0.2, 1)';
        messageDiv.style.opacity = '1';
        messageDiv.style.transform = 'translateY(0)';
    }, 10);

    // Scroll to bottom smoothly
    setTimeout(() => {
        chatMessages.scrollTo({
            top: chatMessages.scrollHeight,
            behavior: 'smooth'
        });
    }, 100);
}

// Add Message with Typewriter Effect
function addMessageWithTypewriter(text, sender) {
    const messageDiv = document.createElement('div');
    messageDiv.className = `message ${sender}-message`;
    messageDiv.style.opacity = '0';
    messageDiv.style.transform = 'translateY(20px)';

    const avatar = document.createElement('div');
    avatar.className = 'message-avatar';
    avatar.textContent = sender === 'bot' ? '🤖' : '👤';

    const content = document.createElement('div');
    content.className = 'message-content';

    const textP = document.createElement('p');
    textP.style.minHeight = '20px';
    content.appendChild(textP);

    messageDiv.appendChild(avatar);
    messageDiv.appendChild(content);
    chatMessages.appendChild(messageDiv);

    // Fade in the message container
    setTimeout(() => {
        messageDiv.style.transition = 'all 0.4s cubic-bezier(0.4, 0, 0.2, 1)';
        messageDiv.style.opacity = '1';
        messageDiv.style.transform = 'translateY(0)';
    }, 10);

    // Typewriter effect
    let index = 0;
    const speed = 20; // milliseconds per character

    function typeWriter() {
        if (index < text.length) {
            textP.textContent += text.charAt(index);
            index++;

            // Scroll to bottom as text appears
            chatMessages.scrollTo({
                top: chatMessages.scrollHeight,
                behavior: 'smooth'
            });

            setTimeout(typeWriter, speed);
        } else {
            // Add reactions after typing is complete
            if (sender === 'bot') {
                const reactions = document.createElement('div');
                reactions.className = 'message-reactions';
                reactions.style.opacity = '0';

                ['👍', '❤️', '😂'].forEach(emoji => {
                    const btn = document.createElement('button');
                    btn.className = 'reaction-btn';
                    btn.textContent = emoji;
                    btn.dataset.emoji = emoji;
                    btn.addEventListener('click', () => handleReaction(btn));
                    reactions.appendChild(btn);
                });

                content.appendChild(reactions);

                // Fade in reactions
                setTimeout(() => {
                    reactions.style.transition = 'opacity 0.3s ease';
                    reactions.style.opacity = '1';
                }, 100);
            }
        }
    }

    // Start typewriter after container fades in
    setTimeout(typeWriter, 400);
}

// Handle Reaction
function handleReaction(btn) {
    const currentCount = btn.dataset.count || 0;
    btn.dataset.count = parseInt(currentCount) + 1;

    // Animate reaction
    btn.style.transform = 'scale(1.4)';
    btn.style.transition = 'transform 0.2s cubic-bezier(0.4, 0, 0.2, 1)';

    setTimeout(() => {
        btn.style.transform = 'scale(1)';
    }, 200);

    // Show count if more than 1
    if (btn.dataset.count > 1) {
        btn.textContent = `${btn.dataset.emoji} ${btn.dataset.count}`;
    }
}

// Get Smart Suggestions
let suggestionTimeout;
chatInput.addEventListener('input', () => {
    clearTimeout(suggestionTimeout);

    const partial = chatInput.value.trim();

    if (partial.length > 2) {
        suggestionTimeout = setTimeout(async () => {
            try {
                const response = await fetch('/suggestions', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json'
                    },
                    body: JSON.stringify({ partial })
                });

                const data = await response.json();
                displaySuggestions(data.suggestions);
            } catch (error) {
                console.error('Error fetching suggestions:', error);
            }
        }, 300);
    } else {
        suggestionsContainer.innerHTML = '';
    }
});

// Display Suggestions
function displaySuggestions(suggestions) {
    suggestionsContainer.innerHTML = '';

    suggestions.slice(0, 5).forEach((suggestion, index) => {
        const chip = document.createElement('div');
        chip.className = 'suggestion-chip';
        chip.textContent = suggestion;
        chip.style.opacity = '0';
        chip.style.transform = 'translateY(10px)';

        chip.addEventListener('click', () => {
            chatInput.value = suggestion;
            suggestionsContainer.innerHTML = '';
            sendMessage();
        });

        suggestionsContainer.appendChild(chip);

        // Staggered animation
        setTimeout(() => {
            chip.style.transition = 'all 0.3s cubic-bezier(0.4, 0, 0.2, 1)';
            chip.style.opacity = '1';
            chip.style.transform = 'translateY(0)';
        }, index * 50);
    });
}

// Send on Enter
chatInput.addEventListener('keypress', (e) => {
    if (e.key === 'Enter' && !chatInput.disabled) {
        sendMessage();
    }
});

// Send Button Click
sendBtn.addEventListener('click', () => {
    if (!sendBtn.disabled) {
        sendMessage();
    }
});

// Minimize Chat
minimizeBtn?.addEventListener('click', () => {
    document.querySelector('.chat-area').style.display = 'none';
    floatingChat.style.display = 'flex';
});

// Restore Chat
floatingChat?.addEventListener('click', () => {
    document.querySelector('.chat-area').style.display = 'flex';
    floatingChat.style.display = 'none';
});

// Load Events on Dashboard
async function loadEvents() {
    try {
        const response = await fetch('/events');
        const data = await response.json();

        if (data.events && data.events.length > 0) {
            console.log('Upcoming events:', data.events);
        }
    } catch (error) {
        console.error('Error loading events:', error);
    }
}

// Time-based background
function updateBackgroundByTime() {
    const hour = new Date().getHours();
    const body = document.body;

    if (hour >= 6 && hour < 12) {
        // Morning
        body.style.setProperty('--time-gradient', 'linear-gradient(135deg, #ffecd2 0%, #fcb69f 100%)');
    } else if (hour >= 12 && hour < 18) {
        // Afternoon
        body.style.setProperty('--time-gradient', 'linear-gradient(135deg, #a8edea 0%, #fed6e3 100%)');
    } else {
        // Evening/Night
        body.style.setProperty('--time-gradient', 'linear-gradient(135deg, #2c3e50 0%, #3498db 100%)');
    }
}

// Initialize
document.addEventListener('DOMContentLoaded', () => {
    loadEvents();
    updateBackgroundByTime();

    // Focus on input
    chatInput?.focus();
});
