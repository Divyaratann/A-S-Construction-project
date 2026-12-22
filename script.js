// JavaScript for A & S Vertex Construction Website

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

// Architectural capabilities & project concepts for a newly launched construction firm
const projectsData = [
    {
        id: 1,
        title: "Modern Luxury Villas & Residences",
        description: "Custom-designed independent bungalows, duplexes, and residential builds crafted with 3D spatial planning, Vastu-compliant layouts, and premium turnkey finishes.",
        image: "static/project_residential.png",
        tags: ["Residential", "Custom Villas", "Turnkey"],
        status: "Ready to Build",
        location: "Indore & MP Region",
        area: "Custom Plot Sizes",
        completion: "3D + Structural",
        type: "Residential"
    },
    {
        id: 2,
        title: "Commercial Plazas & Office Spaces",
        description: "Contemporary corporate offices, retail showrooms, and mixed-use commercial hubs engineered with modern glass curtain facades and efficient floor plates.",
        image: "static/project_commercial.png",
        tags: ["Commercial", "Retail & Office", "Modern Facade"],
        status: "Design & Build",
        location: "Urban Commercial Zones",
        area: "Multi-Storey Scope",
        completion: "RCC & Glass Tech",
        type: "Commercial"
    },
    {
        id: 3,
        title: "Industrial Warehouses & Logistics",
        description: "High-span industrial sheds, manufacturing units, and storage hubs built with heavy-duty tremie flooring, PEB structures, and efficient loading bays.",
        image: "static/hero-project.png",
        tags: ["Industrial", "PEB & Civil", "Heavy Load"],
        status: "Industrial Ready",
        location: "Industrial Belts & SEZs",
        area: "Custom Clear Span",
        completion: "High-Load Specs",
        type: "Industrial"
    },
    {
        id: 4,
        title: "Eco-Smart Sustainable Homes",
        description: "Energy-conscious residential architecture featuring solar-ready roofing, rainwater harvesting pits, cross-ventilation, and low-heat exterior materials.",
        image: "static/project_eco.png",
        tags: ["Eco-Smart", "Solar Ready", "Green Design"],
        status: "Green Concept",
        location: "Indore & Nearby Cities",
        area: "1,500 - 10,000+ Sq. Ft.",
        completion: "Sustainable Specs",
        type: "Residential"
    },
    {
        id: 5,
        title: "Heritage & Commercial Renovations",
        description: "Structural retrofitting, modern facade upgrades, and complete interior remodeling for residential homes, showrooms, and heritage properties.",
        image: "static/project_heritage.png",
        tags: ["Renovation", "Facade Upgrade", "Interiors"],
        status: "Turnkey Fit-Out",
        location: "Homes & Retail Spaces",
        area: "Full Interior & Exterior",
        completion: "Zero-Hassle Execution",
        type: "Commercial"
    },
    {
        id: 6,
        title: "Site Development & Civil Works",
        description: "Township internal roads, stormwater drainage networks, boundary walls, and foundational civil engineering works built strictly to IS standards.",
        image: "static/about-building.png",
        tags: ["Infrastructure", "Civil Works", "Site Prep"],
        status: "Civil Execution",
        location: "Plots & Townships",
        area: "End-to-End Civil Scope",
        completion: "IS-Code Compliant",
        type: "Infrastructure"
    }
];

// Load capabilities dynamically with category filters
function loadProjects(filter = 'all') {
    if (!projectsGrid) return;
    projectsGrid.innerHTML = '';
    
    const filteredProjects = filter === 'all' 
        ? projectsData 
        : projectsData.filter(p => p.type.toLowerCase() === filter.toLowerCase());
        
    filteredProjects.forEach(project => {
        const projectCard = document.createElement('div');
        projectCard.className = 'project-card';
        projectCard.style.cursor = 'pointer';
        projectCard.addEventListener('click', () => {
            const typeSelect = document.getElementById('project_type');
            if (typeSelect) {
                typeSelect.value = project.type;
            }
            scrollToSection('contact');
        });
        projectCard.innerHTML = `
            <div class="project-image">
                <img src="${project.image}" alt="${project.title}">
                <div class="project-hover-overlay">
                    <span>Discuss This Concept &rarr;</span>
                </div>
            </div>
            <div class="project-content">
                <h3>${project.title}</h3>
                <p>${project.description}</p>
                <div class="project-tags">
                    ${project.tags.map(tag => `<span class="tag">${tag}</span>`).join('')}
                    <span class="tag" style="background: rgba(212, 175, 55, 0.15); color: var(--accent-gold);">${project.status}</span>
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
                        <i class="fas fa-layer-group"></i>
                        <span>${project.completion}</span>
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
    const animateElements = document.querySelectorAll('.service-card, .project-card, .stat-item, .contact-item, .social-btn, .feature-item, .timeline-step, .trust-card, .cert-card, .gallery-item, .director-img-wrapper, .director-text-content');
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

// Counter animation for commitment metrics
function animateCounters() {
    const counters = document.querySelectorAll('.stat-item h3');
    
    counters.forEach(counter => {
        const target = parseInt(counter.getAttribute('data-val'), 10);
        const suffixAttr = counter.getAttribute('data-suffix');
        const isPercent = counter.getAttribute('data-percent') === 'true';
        const suffix = suffixAttr !== null ? suffixAttr : (isPercent ? '%' : '+');
        const totalFrames = 45;
        let frame = 0;
        
        const updateCounter = () => {
            frame++;
            const progress = Math.min(frame / totalFrames, 1);
            const value = Math.round(target * progress);
            counter.textContent = value + suffix;
            if (frame < totalFrames) {
                requestAnimationFrame(updateCounter);
            } else {
                counter.textContent = target + suffix;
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
    const cards = document.querySelectorAll('.service-card, .project-card, .stat-item, .contact-item, .social-btn, #aboutImageCard, #directorImageCard, .floating-badge, .feature-item, .step-card, .trust-card, .gallery-item, .cert-card');
    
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
