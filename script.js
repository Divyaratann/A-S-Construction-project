// JavaScript for A&S Construction Website

// Initialize EmailJS
(function() {
    emailjs.init("4JWNq6lF1JoCkiWkR");
})();

// DOM Elements
const hamburger = document.querySelector('.hamburger');
const navMenu = document.querySelector('.nav-menu');
const contactForm = document.getElementById('contactForm');
const projectsGrid = document.getElementById('projectsGrid');

// Mobile Navigation Toggle
if (hamburger) {
    hamburger.addEventListener('click', () => {
        hamburger.classList.toggle('active');
        navMenu.classList.toggle('active');
    });
}

// Close mobile menu when clicking on a link
document.querySelectorAll('.nav-link').forEach(n => n.addEventListener('click', () => {
    hamburger.classList.remove('active');
    navMenu.classList.remove('active');
}));

// Smooth scrolling for navigation links
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function (e) {
        e.preventDefault();
        const target = document.querySelector(this.getAttribute('href'));
        if (target) {
            target.scrollIntoView({
                behavior: 'smooth',
                block: 'start'
            });
        }
    });
});

// Scroll to section function
function scrollToSection(sectionId) {
    const section = document.getElementById(sectionId);
    if (section) {
        section.scrollIntoView({
            behavior: 'smooth',
            block: 'start'
        });
    }
}

// Sticky Navbar & Active link highlights on scroll
const sections = document.querySelectorAll('section');
const navLinks = document.querySelectorAll('.nav-link');

window.addEventListener('scroll', () => {
    const navbar = document.querySelector('.navbar');
    if (navbar) {
        if (window.scrollY > 50) {
            navbar.classList.add('scrolled');
        } else {
            navbar.classList.remove('scrolled');
        }
    }
    
    // Active link highlighting
    let current = '';
    sections.forEach(section => {
        const sectionTop = section.offsetTop;
        const sectionId = section.getAttribute('id');
        if (window.pageYOffset >= sectionTop - 150 && sectionId) {
            const matchingLink = document.querySelector(`.nav-menu a[href="#${sectionId}"]`);
            if (matchingLink) {
                current = sectionId;
            }
        }
    });
    
    if (current) {
        navLinks.forEach(link => {
            link.classList.remove('active');
            if (link.getAttribute('href').slice(1) === current) {
                link.classList.add('active');
            }
        });
    }
});

// Expanded projects data with Locations, Areas, Completion Years, and Categories
const projectsData = [
    {
        id: 1,
        title: "Modern Residential Complex",
        description: "A contemporary residential development featuring luxury apartments with premium modern amenities and sustainable architectural design.",
        image: "static/project_residential.png",
        tags: ["Residential", "Luxury", "Smart Home"],
        status: "Completed",
        location: "Indore, Madhya Pradesh",
        area: "1,20,000 Sq. Ft.",
        completion: "2025",
        type: "Residential"
    },
    {
        id: 2,
        title: "Commercial Office Building",
        description: "A 15-story corporate commercial complex with modern glass curtain walls and state-of-the-art HVAC systems.",
        image: "static/project_commercial.png",
        tags: ["Commercial", "Office", "Skyscraper"],
        status: "In Progress",
        location: "Mumbai, Maharashtra",
        area: "3,50,000 Sq. Ft.",
        completion: "2026",
        type: "Commercial"
    },
    {
        id: 3,
        title: "Heritage Renovation Project",
        description: "Restoration and safety modernization of a historic palace structure, preserving heritage details with modern glass integrations.",
        image: "static/project_heritage.png",
        tags: ["Renovation", "Heritage", "Restoration"],
        status: "Completed",
        location: "Udaipur, Rajasthan",
        area: "45,000 Sq. Ft.",
        completion: "2025",
        type: "Commercial"
    },
    {
        id: 4,
        title: "Eco-Friendly Housing",
        description: "Sustainable green housing tract featuring timber framing, solar panels, and rainwater storage tanks.",
        image: "static/project_eco.png",
        tags: ["Eco-friendly", "Sustainable", "Green"],
        status: "Planning",
        location: "Pune, Maharashtra",
        area: "80,000 Sq. Ft.",
        completion: "2026",
        type: "Residential"
    },
    {
        id: 5,
        title: "Shopping Mall Development",
        description: "A luxury shopping mall containing modern retail stores, entertainment complexes, and multi-tier parking zones.",
        image: "static/about-building.png",
        tags: ["Commercial", "Retail", "Urban Hub"],
        status: "In Progress",
        location: "Bhopal, Madhya Pradesh",
        area: "2,10,000 Sq. Ft.",
        completion: "2026",
        type: "Commercial"
    },
    {
        id: 6,
        title: "Industrial Logistics Park",
        description: "Large-scale industrial logistics park designed for smart manufacturing, storage, and logistical operations.",
        image: "static/hero-project.png",
        tags: ["Industrial", "Logistics", "Manufacturing"],
        status: "Completed",
        location: "Pithampur, Madhya Pradesh",
        area: "5,00,000 Sq. Ft.",
        completion: "2025",
        type: "Industrial"
    },
    {
        id: 7,
        title: "Metro Elevated Corridor",
        description: "Elevated concrete structural metro corridor project spanning urban intersections for improved city transit.",
        image: "static/hero-project.png",
        tags: ["Infrastructure", "Transit", "Civil Engineering"],
        status: "Completed",
        location: "Indore, Madhya Pradesh",
        area: "12.5 Kilometers",
        completion: "2025",
        type: "Infrastructure"
    }
];

// Load projects dynamically with category filters
function loadProjects(filter = 'all') {
    if (!projectsGrid) return;
    projectsGrid.innerHTML = '';
    
    const filteredProjects = filter === 'all' 
        ? projectsData 
        : projectsData.filter(p => p.type.toLowerCase() === filter.toLowerCase());
        
    filteredProjects.forEach(project => {
        const projectCard = document.createElement('div');
        projectCard.className = 'project-card';
        projectCard.innerHTML = `
            <div class="project-image">
                <img src="${project.image}" alt="${project.title}">
                <div class="project-hover-overlay">
                    <span>View Project &rarr;</span>
                </div>
            </div>
            <div class="project-content">
                <h3>${project.title}</h3>
                <p>${project.description}</p>
                <div class="project-tags">
                    ${project.tags.map(tag => `<span class="tag">${tag}</span>`).join('')}
                    <span class="tag" style="background: rgba(245, 158, 11, 0.15); color: var(--accent-gold);">${project.status}</span>
                </div>
                <div class="project-meta-details">
                    <div class="meta-detail-item">
                        <i class="fas fa-map-marker-alt"></i>
                        <span>${project.location}</span>
                    </div>
                    <div class="meta-detail-item">
                        <i class="fas fa-ruler-combined"></i>
                        <span>${project.area}</span>
                    </div>
                    <div class="meta-detail-item">
                        <i class="fas fa-calendar-alt"></i>
                        <span>Year: ${project.completion}</span>
                    </div>
                    <div class="meta-detail-item">
                        <i class="fas fa-building"></i>
                        <span>${project.type}</span>
                    </div>
                </div>
            </div>
        `;
        projectsGrid.appendChild(projectCard);
    });
}

// Contact form handling with EmailJS
if (contactForm) {
    contactForm.addEventListener('submit', function(e) {
        e.preventDefault();
        
        const submitBtn = document.getElementById('submitBtn');
        const originalText = submitBtn.innerHTML;
        
        submitBtn.innerHTML = '<span class="loading"></span> Sending...';
        submitBtn.disabled = true;
        
        emailjs.sendForm('service_rpjft3h', 'template_uy4s907', this)
            .then(() => {
                showMessage('Message sent successfully! We will get back to you soon.', 'success');
                contactForm.reset();
            })
            .catch((error) => {
                console.error('EmailJS Error:', error);
                showMessage('Sorry, there was an error sending your message. Please try again.', 'error');
            })
            .finally(() => {
                submitBtn.innerHTML = originalText;
                submitBtn.disabled = false;
            });
    });
}

// Show message helper
function showMessage(text, type) {
    const existingMessage = document.querySelector('.message');
    if (existingMessage) {
        existingMessage.remove();
    }
    
    const message = document.createElement('div');
    message.className = `message ${type}`;
    message.textContent = text;
    
    if (contactForm) {
        contactForm.parentNode.insertBefore(message, contactForm);
    }
    
    setTimeout(() => {
        if (message.parentNode) {
            message.remove();
        }
    }, 5000);
}

// Intersection Observer for scroll animations
const observerOptions = {
    threshold: 0.1,
    rootMargin: '0px 0px -50px 0px'
};

const observer = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
        if (entry.isIntersecting) {
            entry.target.style.opacity = '1';
            entry.target.style.transform = 'translateY(0)';
        }
    });
}, observerOptions);

// Document Ready Operations
document.addEventListener('DOMContentLoaded', () => {
    // Load projects
    loadProjects('all');
    
    // Set up filter buttons events
    const filterButtons = document.querySelectorAll('.filter-btn');
    filterButtons.forEach(btn => {
        btn.addEventListener('click', () => {
            filterButtons.forEach(b => b.classList.remove('active'));
            btn.classList.add('active');
            const filterValue = btn.getAttribute('data-filter');
            loadProjects(filterValue);
            
            // Re-apply 3D tilt to newly loaded project cards
            setTimeout(init3DTilt, 100);
        });
    });
    
    // Set up viewport animations
    const animateElements = document.querySelectorAll('.service-card, .project-card, .stat-item, .contact-item, .social-btn, .feature-item, .timeline-step, .trust-card, .cert-card, .award-card, .gallery-item, .director-img-wrapper, .director-text-content, .testimonial-card');
    animateElements.forEach(el => {
        el.style.opacity = '0';
        el.style.transform = 'translateY(30px)';
        el.style.transition = 'opacity 0.6s ease, transform 0.6s ease';
        observer.observe(el);
    });
    
    // Initialize 3D Perspective Tilt effect
    init3DTilt();
    
    // About Section Tabs Switcher
    const tabButtons = document.querySelectorAll('.tab-btn');
    const tabPanels = document.querySelectorAll('.tab-panel');
    
    if (tabButtons.length > 0 && tabPanels.length > 0) {
        tabButtons.forEach(btn => {
            btn.addEventListener('click', () => {
                tabButtons.forEach(b => b.classList.remove('active'));
                tabPanels.forEach(p => p.classList.remove('active'));
                
                btn.classList.add('active');
                const targetId = btn.getAttribute('data-tab');
                const panel = document.getElementById(targetId);
                if (panel) {
                    panel.classList.add('active');
                }
            });
        });
    }
});

// Counter animation for stats
function animateCounters() {
    const counters = document.querySelectorAll('.stat-item h3');
    
    counters.forEach(counter => {
        const target = parseInt(counter.getAttribute('data-val'));
        const isPercent = counter.getAttribute('data-percent') === 'true';
        const increment = target / 80; // 80 frames
        let current = 0;
        
        const updateCounter = () => {
            if (current < target) {
                current += increment;
                counter.textContent = Math.ceil(current) + (isPercent ? '%' : '+');
                requestAnimationFrame(updateCounter);
            } else {
                counter.textContent = target + (isPercent ? '%' : '+');
            }
        };
        
        updateCounter();
    });
}

// Trigger counter animation when stats section is visible
const statsObserver = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
        if (entry.isIntersecting) {
            animateCounters();
            statsObserver.unobserve(entry.target);
        }
    });
}, { threshold: 0.5 });

document.addEventListener('DOMContentLoaded', () => {
    const statsSection = document.querySelector('.stats-bar-grid');
    if (statsSection) {
        statsObserver.observe(statsSection);
    }
});

// Initialize 3D Perspective Tilt for Premium Aesthetic
function init3DTilt() {
    const cards = document.querySelectorAll('.service-card, .project-card, .stat-item, .contact-item, .social-btn, #aboutImageCard, #directorImageCard, .floating-badge, .feature-item, .step-card, .trust-card, .gallery-item, .cert-card, .award-card, .testimonial-card');
    
    cards.forEach(card => {
        // Add shine overlay
        let shine = card.querySelector('.shine-overlay');
        if (!shine) {
            shine = document.createElement('div');
            shine.className = 'shine-overlay';
            card.appendChild(shine);
        }
        
        // Custom base rotations for image cards and badges
        const isHero = card.id === 'heroImageCard';
        const isAbout = card.id === 'aboutImageCard';
        const isDirector = card.id === 'directorImageCard';
        const isBadge = card.classList.contains('floating-badge');
        const isSocial = card.classList.contains('social-btn');
        
        const baseX = isHero ? 12 : (isAbout ? 8 : (isDirector ? 5 : 0));
        const baseY = isHero ? -18 : (isAbout ? 15 : (isDirector ? -10 : 0));
        const maxTilt = (isHero || isAbout || isDirector) ? 8 : (isBadge ? 18 : (isSocial ? 20 : 12));
        
        // Mouse Move Event: Rotate card toward cursor position
        card.addEventListener('mousemove', e => {
            const rect = card.getBoundingClientRect();
            const x = e.clientX - rect.left;
            const y = e.clientY - rect.top;
            
            const percentX = (x / rect.width) - 0.5;
            const percentY = (y / rect.height) - 0.5;
            
            const tiltX = baseX + (percentY * -maxTilt);
            const tiltY = baseY + (percentX * maxTilt);
            const scale = (isHero || isAbout || isDirector) ? 1.01 : (isBadge ? 1.05 : 1.03);
            const zTrans = isBadge ? (card.classList.contains('badge-center-left') ? 'translateZ(70px) translateY(-50%)' : 'translateZ(70px)') : '';
            
            card.style.transform = `perspective(1000px) rotateX(${tiltX.toFixed(2)}deg) rotateY(${tiltY.toFixed(2)}deg) scale3d(${scale}, ${scale}, ${scale}) ${zTrans}`;
            card.style.setProperty('--shine-x', `${x}px`);
            card.style.setProperty('--shine-y', `${y}px`);
        });
        
        // Mouse Enter: Quick transition for responsive tracking
        card.addEventListener('mouseenter', () => {
            card.style.transition = 'transform 0.08s ease, box-shadow 0.2s ease';
            if (shine) shine.style.opacity = '1';
        });
        
        // Mouse Leave: Smooth reset back to baseline rotation
        card.addEventListener('mouseleave', () => {
            card.style.transition = 'transform 0.4s ease, box-shadow 0.4s ease';
            const zTrans = isBadge ? (card.classList.contains('badge-center-left') ? 'translateZ(50px) translateY(-50%)' : 'translateZ(50px)') : '';
            card.style.transform = `perspective(1000px) rotateX(${baseX}deg) rotateY(${baseY}deg) scale3d(1, 1, 1) ${zTrans}`;
            if (shine) {
                shine.style.opacity = '0';
            }
        });
    });
}

// Export functions for potential use in other scripts
window.AandSConstruction = {
    scrollToSection,
    showMessage,
    loadProjects,
    init3DTilt
};
