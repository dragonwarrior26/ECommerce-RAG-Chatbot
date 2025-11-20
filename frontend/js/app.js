const chatContainer = document.getElementById('chat-container');
const chatForm = document.getElementById('chat-form');
const userInput = document.getElementById('user-input');
const sendBtn = document.getElementById('send-btn');

// API URL - Assuming backend runs on localhost:8000
const API_URL = 'http://localhost:8000';

function setQuery(text) {
    userInput.value = text;
    userInput.focus();
}

function createMessageBubble(content, isUser = false) {
    const wrapper = document.createElement('div');
    wrapper.className = `flex gap-4 animate-slide-up ${isUser ? 'flex-row-reverse' : ''}`;

    const avatar = document.createElement('div');
    avatar.className = `w-10 h-10 rounded-full flex-shrink-0 flex items-center justify-center shadow-lg ${isUser ? 'bg-gray-700' : 'bg-gradient-to-br from-primary to-secondary'}`;
    avatar.innerHTML = isUser
        ? '<svg xmlns="http://www.w3.org/2000/svg" class="h-5 w-5 text-gray-300" fill="none" viewBox="0 0 24 24" stroke="currentColor"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M16 7a4 4 0 11-8 0 4 4 0 018 0zM12 14a7 7 0 00-7 7h14a7 7 0 00-7-7z" /></svg>'
        : '<svg xmlns="http://www.w3.org/2000/svg" class="h-6 w-6 text-white" fill="none" viewBox="0 0 24 24" stroke="currentColor"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M8 10h.01M12 10h.01M16 10h.01M9 16H5a2 2 0 01-2-2V6a2 2 0 012-2h14a2 2 0 012 2v8a2 2 0 01-2 2h-5l-5 5v-5z" /></svg>';

    const messageCol = document.createElement('div');
    messageCol.className = `flex flex-col gap-2 max-w-[80%] ${isUser ? 'items-end' : 'items-start'}`;

    const bubble = document.createElement('div');
    bubble.className = `glass-panel p-4 rounded-2xl shadow-sm text-gray-100 ${isUser ? 'bg-white/10 rounded-tr-none' : 'rounded-tl-none'}`;
    bubble.textContent = content;

    messageCol.appendChild(bubble);
    wrapper.appendChild(avatar);
    wrapper.appendChild(messageCol);

    return { wrapper, messageCol };
}

function createProductCarousel(products) {
    const container = document.createElement('div');
    container.className = 'flex gap-4 overflow-x-auto pb-4 w-full scrollbar-hide snap-x';

    products.forEach(product => {
        const card = document.createElement('div');
        card.className = 'min-w-[240px] w-[240px] glass-panel rounded-xl overflow-hidden flex-shrink-0 snap-center hover:bg-white/5 transition-colors cursor-pointer group';
        
        // Add click listener
        card.onclick = () => showProductDetails(product);

        card.innerHTML = `
            <div class="h-32 bg-gray-800 relative overflow-hidden">
                <img src="${product.image}" alt="${product.name}" class="w-full h-full object-cover group-hover:scale-110 transition-transform duration-500">
                <div class="absolute top-2 right-2 bg-black/60 backdrop-blur-md px-2 py-1 rounded-lg text-xs font-bold text-white">
                    $${product.price}
                </div>
            </div>
            <div class="p-3">
                <div class="text-xs text-primary font-semibold mb-1">${product.category}</div>
                <h4 class="font-bold text-white mb-1 truncate">${product.name}</h4>
                <p class="text-xs text-gray-400 line-clamp-2">${product.description}</p>
            </div>
        `;
        container.appendChild(card);
    });

    return container;
}

// Modal Logic
const modal = document.getElementById('product-modal');
const modalContent = document.getElementById('modal-content');
const modalImage = document.getElementById('modal-image');
const modalPrice = document.getElementById('modal-price');
const modalCategory = document.getElementById('modal-category');
const modalTitle = document.getElementById('modal-title');
const modalDescription = document.getElementById('modal-description');

function showProductDetails(product) {
    modalImage.src = product.image;
    modalPrice.textContent = `$${product.price}`;
    modalCategory.textContent = product.category;
    modalTitle.textContent = product.name;
    modalDescription.textContent = product.description;
    
    modal.classList.remove('hidden');
    // Small delay to allow display:block to apply before opacity transition
    setTimeout(() => {
        modal.classList.remove('opacity-0');
        modalContent.classList.remove('scale-95');
        modalContent.classList.add('scale-100');
    }, 10);
}

function closeModal() {
    modal.classList.add('opacity-0');
    modalContent.classList.remove('scale-100');
    modalContent.classList.add('scale-95');
    
    setTimeout(() => {
        modal.classList.add('hidden');
    }, 300);
}

// Close modal when clicking outside
window.onclick = function(event) {
    if (event.target == modal) {
        closeModal();
    }
}

function createLoadingBubble() {
    const wrapper = document.createElement('div');
    wrapper.className = 'flex gap-4 animate-slide-up';
    wrapper.id = 'loading-bubble';

    const avatar = document.createElement('div');
    avatar.className = 'w-10 h-10 rounded-full bg-gradient-to-br from-primary to-secondary flex-shrink-0 flex items-center justify-center shadow-lg';
    avatar.innerHTML = '<svg xmlns="http://www.w3.org/2000/svg" class="h-6 w-6 text-white" fill="none" viewBox="0 0 24 24" stroke="currentColor"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M8 10h.01M12 10h.01M16 10h.01M9 16H5a2 2 0 01-2-2V6a2 2 0 012-2h14a2 2 0 012 2v8a2 2 0 01-2 2h-5l-5 5v-5z" /></svg>';

    const bubble = document.createElement('div');
    bubble.className = 'glass-panel p-4 rounded-2xl rounded-tl-none text-gray-100 flex gap-1 items-center h-14';
    bubble.innerHTML = `
        <div class="w-2 h-2 bg-white rounded-full typing-dot"></div>
        <div class="w-2 h-2 bg-white rounded-full typing-dot"></div>
        <div class="w-2 h-2 bg-white rounded-full typing-dot"></div>
    `;

    wrapper.appendChild(avatar);
    wrapper.appendChild(bubble);
    return wrapper;
}

async function handleSubmit(e) {
    e.preventDefault();
    const message = userInput.value.trim();
    if (!message) return;

    // 1. Add User Message
    const { wrapper } = createMessageBubble(message, true);
    chatContainer.appendChild(wrapper);
    userInput.value = '';
    chatContainer.scrollTop = chatContainer.scrollHeight;

    // 2. Show Loading
    const loading = createLoadingBubble();
    chatContainer.appendChild(loading);
    chatContainer.scrollTop = chatContainer.scrollHeight;
    sendBtn.disabled = true;

    try {
        // 3. Call API
        const response = await fetch(`${API_URL}/chat`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ message })
        });
        const data = await response.json();

        // 4. Remove Loading
        loading.remove();

        // 5. Add Bot Response
        const { wrapper: botWrapper, messageCol } = createMessageBubble(data.response);

        // 6. Add Products if available
        if (data.products && data.products.length > 0) {
            const carousel = createProductCarousel(data.products);
            messageCol.appendChild(carousel);
        }

        chatContainer.appendChild(botWrapper);

    } catch (error) {
        console.error('Error:', error);
        loading.remove();
        const { wrapper: errorWrapper } = createMessageBubble("Sorry, I'm having trouble connecting to the server. Please try again.");
        chatContainer.appendChild(errorWrapper);
    } finally {
        sendBtn.disabled = false;
        chatContainer.scrollTop = chatContainer.scrollHeight;
    }
}
