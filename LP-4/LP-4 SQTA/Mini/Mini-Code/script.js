// --- CONFIGURATION ---
const API_BASE_URL = 'https://disease.sh/v3/covid-19';
const BACKEND_API_URL = 'http://localhost:3000';

// --- REGEX FOR VALIDATION ---
const REGEX = {
    username: /^[a-zA-Z0-9_]{3,16}$/, // 3-16 chars, letters, numbers, underscore
    email: /^[a-zA-Z0-9._-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,6}$/,
    password: /^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@$!%*?&])[A-Za-z\d@$!%*?&]{8,}$/ // Min 8 chars, 1 uppercase, 1 lowercase, 1 number, 1 special char
};

// --- DOM ELEMENT SELECTORS ---
const el = {
    totalCases: document.getElementById('total-cases'),
    totalDeaths: document.getElementById('total-deaths'),
    totalRecovered: document.getElementById('total-recovered'),
    countrySearchInput: document.getElementById('country-search'),
    countryResultDiv: document.getElementById('country-result'),
    registrationForm: document.getElementById('registration-form'),
    commentForm: document.getElementById('comment-form'),
    commentsList: document.getElementById('comments-list'),
    regMessage: document.getElementById('reg-message'),
    commentMessage: document.getElementById('comment-message')
};

// --- API FETCH FUNCTIONS ---

/**
 * Fetches and displays global COVID-19 stats.
 */
async function getGlobalData() {
    try {
        const response = await fetch(`${API_BASE_URL}/all`);
        if (!response.ok) throw new Error('Network response was not ok.');
        const data = await response.json();

        el.totalCases.textContent = data.cases.toLocaleString();
        el.totalDeaths.textContent = data.deaths.toLocaleString();
        el.totalRecovered.textContent = data.recovered.toLocaleString();
    } catch (error) {
        console.error("Error fetching global data:", error);
        el.totalCases.textContent = 'Error';
        el.totalDeaths.textContent = 'Error';
        el.totalRecovered.textContent = 'Error';
    }
}

/**
 * Fetches and displays COVID-19 stats for a specific country.
 */
async function getCountryData() {
    const countryName = el.countrySearchInput.value.trim();
    if (!countryName) {
        alert("Please enter a country name.");
        return;
    }

    try {
        const response = await fetch(`${API_BASE_URL}/countries/${countryName}`);
        if (!response.ok) throw new Error('Country not found or API error.');
        const data = await response.json();

        el.countryResultDiv.innerHTML = `
            <h3 class="text-2xl font-bold mb-2">${data.country} <img src="${data.countryInfo.flag}" class="inline-block w-8 h-5 ml-2 rounded"></h3>
            <div class="grid grid-cols-2 md:grid-cols-4 gap-4">
                <p><strong>Cases:</strong> ${data.cases.toLocaleString()}</p>
                <p><strong>Deaths:</strong> ${data.deaths.toLocaleString()}</p>
                <p><strong>Recovered:</strong> ${data.recovered.toLocaleString()}</p>
                <p><strong>Today's Cases:</strong> ${data.todayCases.toLocaleString()}</p>
            </div>
        `;
        el.countryResultDiv.classList.remove('hidden');
    } catch (error) {
        console.error("Error fetching country data:", error);
        el.countryResultDiv.innerHTML = `<p class="text-red-400">${error.message}</p>`;
        el.countryResultDiv.classList.remove('hidden');
    }
}

/**
 * Fetches and displays all comments.
 */
async function getComments() {
    try {
        const response = await fetch(`${BACKEND_API_URL}/comments`);
        const comments = await response.json();
        el.commentsList.innerHTML = comments.map(comment => `
            <div class="bg-gray-700 p-3 rounded-lg">
                <p class="font-bold text-cyan-400">${comment.username}</p>
                <p class="text-gray-300">${comment.comment_text}</p>
            </div>
        `).join('');
    } catch (error) {
        console.error("Error fetching comments:", error);
        el.commentsList.innerHTML = `<p class="text-red-400">Could not load comments.</p>`;
    }
}

// --- FORM SUBMISSION HANDLERS ---

el.registrationForm.addEventListener('submit', async(e) => {
    e.preventDefault();
    const username = document.getElementById('username').value;
    const email = document.getElementById('email').value;
    const password = document.getElementById('password').value;

    // Client-side validation
    // Regulae exp test
    const isUsernameValid = REGEX.username.test(username);
    const isEmailValid = REGEX.email.test(email);
    const isPasswordValid = REGEX.password.test(password);

    document.getElementById('username-error').classList.toggle('hidden', isUsernameValid);
    document.getElementById('email-error').classList.toggle('hidden', isEmailValid);
    document.getElementById('password-error').classList.toggle('hidden', isPasswordValid);
    
    if (!isUsernameValid || !isEmailValid || !isPasswordValid) return;

    try {
        const response = await fetch(`${BACKEND_API_URL}/register`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ username, email, password })
        });
        const result = await response.json();
        el.regMessage.textContent = result.message;
        el.regMessage.style.color = response.ok ? 'lightgreen' : 'salmon';
        if (response.ok) el.registrationForm.reset();
        
    } catch (error) {
        el.regMessage.textContent = "Registration failed. Server error.";
        el.regMessage.style.color = 'salmon';
    }
});

el.commentForm.addEventListener('submit', async (e) => {
    e.preventDefault();
    const username = document.getElementById('comment-user').value;
    const comment_text = document.getElementById('comment-text').value;

    try {
        const response = await fetch(`${BACKEND_API_URL}/comments`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ username, comment_text })
        });
        const result = await response.json();
        el.commentMessage.textContent = result.message;
        el.commentMessage.style.color = response.ok ? 'lightgreen' : 'salmon';

        if(response.ok) {
            el.commentForm.reset();
            getComments(); // Refresh comments list
        }
    } catch (error) {
        el.commentMessage.textContent = "Could not post comment. Server error.";
        el.commentMessage.style.color = 'salmon';
    }
});


// --- INITIALIZATION ---
document.addEventListener('DOMContentLoaded', () => {
    getGlobalData();
    getComments();
});