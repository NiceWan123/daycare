
document.addEventListener('DOMContentLoaded', function() {
    const chatbotButton = document.getElementById('chatbot-button');
    const chatbotWindow = document.getElementById('chatbot-window');
    const chatbotClose = document.getElementById('chatbot-close');
    const chatbotInput = document.getElementById('chatbot-input');
    const chatbotSend = document.getElementById('chatbot-send');
    const chatbotMessages = document.getElementById('chatbot-messages');
    const teacherChatOption = document.getElementById('teacher-chat-option');
    const teacherSelect = document.getElementById('teacher-select');
    const requestTeacherBtn = document.getElementById('request-teacher-btn');
    
    // Toggle chatbot window
    chatbotButton.addEventListener('click', function() {
        chatbotWindow.style.display = chatbotWindow.style.display === 'none' ? 'flex' : 'none';
    });
    
    chatbotClose.addEventListener('click', function() {
        chatbotWindow.style.display = 'none';
    });
    
    // Send message
    function sendMessage() {
        const question = chatbotInput.value.trim();
        if (!question) return;
        
        // Display user message
        addMessage(question, 'user');
        chatbotInput.value = '';
        
        // Show typing indicator
        showTypingIndicator();
        
        // Send to server
        fetch('/information/chatbot/query/', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/x-www-form-urlencoded',
                'X-CSRFToken': getCookie('csrftoken')
            },
            body: `question=${encodeURIComponent(question)}`
        })
        .then(response => response.json())
        .then(data => {
            removeTypingIndicator();
            addMessage(data.answer, 'bot');
            
            if (data.suggest_teacher) {
                teacherChatOption.style.display = 'block';
            }
        })
        .catch(error => {
            removeTypingIndicator();
            addMessage('Sorry, something went wrong. Please try again.', 'bot');
            console.error('Error:', error);
        });
    }
    
    chatbotSend.addEventListener('click', sendMessage);
    chatbotInput.addEventListener('keypress', function(e) {
        if (e.key === 'Enter') {
            sendMessage();
        }
    });
    
    // Request teacher chat
    requestTeacherBtn.addEventListener('click', function() {
        const teacherId = teacherSelect.value;
        if (!teacherId) {
            alert('Please select a teacher');
            return;
        }
        
        fetch('/information/chatbot/request-teacher/', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/x-www-form-urlencoded',
                'X-CSRFToken': getCookie('csrftoken')
            },
            body: `teacher_id=${teacherId}&subject=Help Request`
        })
        .then(response => response.json())
        .then(data => {
            if (data.success) {
                addMessage('Great! I\'ve connected you with the teacher. They will respond when available.', 'bot');
                teacherChatOption.style.display = 'none';
                
                // Redirect to chat room
                setTimeout(() => {
                    window.location.href = `/information/chat/${data.chat_room_id}/`;
                }, 1500);
            }
        })
        .catch(error => {
            console.error('Error:', error);
            alert('Failed to connect with teacher');
        });
    });
    
    // Helper functions
    function addMessage(text, type) {
        const messageDiv = document.createElement('div');
        messageDiv.className = type === 'user' ? 'user-message' : 'bot-message';
        messageDiv.innerHTML = `<p>${text}</p>`;
        chatbotMessages.appendChild(messageDiv);
        chatbotMessages.scrollTop = chatbotMessages.scrollHeight;
    }
    
    function showTypingIndicator() {
        const indicator = document.createElement('div');
        indicator.className = 'typing-indicator';
        indicator.id = 'typing-indicator';
        indicator.innerHTML = '<span></span><span></span><span></span>';
        chatbotMessages.appendChild(indicator);
        chatbotMessages.scrollTop = chatbotMessages.scrollHeight;
    }
    
    function removeTypingIndicator() {
        const indicator = document.getElementById('typing-indicator');
        if (indicator) {
            indicator.remove();
        }
    }
    
    function getCookie(name) {
        let cookieValue = null;
        if (document.cookie && document.cookie !== '') {
            const cookies = document.cookie.split(';');
            for (let i = 0; i < cookies.length; i++) {
                const cookie = cookies[i].trim();
                if (cookie.substring(0, name.length + 1) === (name + '=')) {
                    cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                    break;
                }
            }
        }
        return cookieValue;
    }
});