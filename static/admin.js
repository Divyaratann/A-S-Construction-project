// Admin Dashboard Logic for A & S Vertex Construction

// Elements
const contactsBody = document.getElementById('contactsBody');
const totalMessagesEl = document.getElementById('totalMessages');
const resolvedMessagesEl = document.getElementById('resolvedMessages');
const pendingMessagesEl = document.getElementById('pendingMessages');
const refreshBtn = document.getElementById('refreshBtn');
const messageModal = document.getElementById('messageModal');
const modalDetails = document.getElementById('modalDetails');
const closeModal = document.querySelector('.close-modal');

// API Endpoints
const API_URL = '/api/contacts';
const STATS_URL = '/api/stats';

// State
let allContacts = [];

// Load stats and contacts on start
document.addEventListener('DOMContentLoaded', () => {
    fetchData();
    
    // Refresh button
    refreshBtn.addEventListener('click', () => {
        refreshBtn.innerHTML = '<i class="fas fa-sync-alt fa-spin"></i> Loading...';
        fetchData();
    });

    // Close modal
    closeModal.addEventListener('click', () => {
        messageModal.style.display = 'none';
    });

    window.onclick = (event) => {
        if (event.target == messageModal) {
            messageModal.style.display = 'none';
        }
    };
});

// Fetch all data
async function fetchData() {
    try {
        await Promise.all([
            loadContacts(),
            loadStats()
        ]);
    } catch (error) {
        console.error('Error fetching data:', error);
    } finally {
        refreshBtn.innerHTML = '<i class="fas fa-sync-alt"></i> Refresh';
    }
}

// Load stats
async function loadStats() {
    try {
        const response = await fetch(STATS_URL);
        const stats = await response.json();
        
        totalMessagesEl.textContent = stats.total_contacts || 0;
        // Mocking resolved/pending for now since status isn't fully in the stats API yet
        // In real app, we'd filter allContacts locally
    } catch (error) {
        console.error('Error loading stats:', error);
    }
}

// Load contacts
async function loadContacts() {
    try {
        const response = await fetch(API_URL);
        allContacts = await response.json();
        
        renderContacts(allContacts);
        updateLocalStats(allContacts);
    } catch (error) {
        console.error('Error loading contacts:', error);
    }
}

function updateLocalStats(contacts) {
    const resolved = contacts.filter(c => c.status === 'read').length;
    const pending = contacts.filter(c => c.status === 'new').length;
    
    resolvedMessagesEl.textContent = resolved;
    pendingMessagesEl.textContent = pending;
    totalMessagesEl.textContent = contacts.length;
}

// Render contacts list
function renderContacts(contacts) {
    contactsBody.innerHTML = '';
    
    if (contacts.length === 0) {
        contactsBody.innerHTML = '<tr><td colspan="5" style="text-align: center; color: #94a3b8;">No messages found.</td></tr>';
        return;
    }

    contacts.forEach(contact => {
        const date = new Date(contact.created_at).toLocaleDateString();
        const row = document.createElement('tr');
        row.innerHTML = `
            <td style="color: var(--text-gray);">${date}</td>
            <td>
                <div style="font-weight: 600;">${contact.name}</div>
                <div style="font-size: 0.8rem; color: var(--text-gray);">${contact.email}</div>
            </td>
            <td>${contact.service}</td>
            <td><span class="status-badge ${contact.status}">${contact.status.toUpperCase()}</span></td>
            <td>
                <button class="btn-action" onclick="viewDetails(${contact.id})" title="View Details">
                    <i class="fas fa-eye"></i>
                </button>
                <button class="btn-action" onclick="toggleStatus(${contact.id}, '${contact.status}')" title="Change Status">
                    <i class="fas fa-check"></i>
                </button>
                <button class="btn-action btn-delete" onclick="deleteContact(${contact.id})" title="Delete">
                    <i class="fas fa-trash-alt"></i>
                </button>
            </td>
        `;
        contactsBody.appendChild(row);
    });
}

// View details
window.viewDetails = function(id) {
    const contact = allContacts.find(c => c.id === id);
    if (!contact) return;

    modalDetails.innerHTML = `
        <div class="detail-view">
            <h2>Submission Details</h2>
            <div class="detail-item">
                <div class="detail-label">Name</div>
                <div class="detail-value">${contact.name}</div>
            </div>
            <div class="detail-item">
                <div class="detail-label">Email</div>
                <div class="detail-value">${contact.email}</div>
            </div>
             <div class="detail-item">
                <div class="detail-label">Phone</div>
                <div class="detail-value">${contact.phone || 'N/A'}</div>
            </div>
            <div class="detail-item">
                <div class="detail-label">Service Required</div>
                <div class="detail-value">${contact.service}</div>
            </div>
            <div class="detail-item">
                <div class="detail-label">Message</div>
                <div class="message-body">${contact.message}</div>
            </div>
        </div>
    `;
    messageModal.style.display = 'block';
    
    // Automatically mark as read if it was new
    if (contact.status === 'new') {
        toggleStatus(id, 'new', true);
    }
};

// Toggle status
window.toggleStatus = async function(id, currentStatus, silent = false) {
    const newStatus = currentStatus === 'new' ? 'read' : 'new';
    
    try {
        const response = await fetch(`/api/contacts/${id}/status`, {
            method: 'PUT',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ status: newStatus })
        });

        if (response.ok) {
            if (!silent) {
                const index = allContacts.findIndex(c => c.id === id);
                allContacts[index].status = newStatus;
                renderContacts(allContacts);
                updateLocalStats(allContacts);
            } else {
                // Background refresh
                loadContacts();
            }
        }
    } catch (error) {
        console.error('Error updating status:', error);
    }
};

// Delete contact
window.deleteContact = async function(id) {
    if (!confirm('Are you sure you want to delete this message?')) return;

    try {
        const response = await fetch(`/api/contacts/${id}`, {
            method: 'DELETE'
        });

        if (response.ok) {
            allContacts = allContacts.filter(c => c.id !== id);
            renderContacts(allContacts);
            updateLocalStats(allContacts);
        }
    } catch (error) {
        console.error('Error deleting contact:', error);
    }
};

// Logout (mock)
document.getElementById('logoutBtn').addEventListener('click', () => {
    window.location.href = '/';
});
