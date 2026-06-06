package com.asconstruction.config;

import com.asconstruction.model.Project;
import com.asconstruction.model.Service;
import com.asconstruction.repository.ProjectRepository;
import com.asconstruction.repository.ServiceRepository;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.CommandLineRunner;
import org.springframework.stereotype.Component;

@Component
public class DataInitializer implements CommandLineRunner {
    
    @Autowired
    private ServiceRepository serviceRepository;
    
    @Autowired
    private ProjectRepository projectRepository;
    
    @Override
    public void run(String... args) throws Exception {
        // Initialize services if empty
        if (serviceRepository.count() == 0) {
            serviceRepository.save(new Service(
                "Residential Construction",
                "Custom homes, renovations, and residential developments with attention to detail and quality craftsmanship.",
                "fas fa-home"
            ));
            
            serviceRepository.save(new Service(
                "Commercial Construction",
                "Office buildings, retail spaces, and commercial complexes designed for functionality and efficiency.",
                "fas fa-building"
            ));
            
            serviceRepository.save(new Service(
                "Renovation & Remodeling",
                "Transform existing spaces with our expert renovation services and modern design solutions.",
                "fas fa-tools"
            ));
            
            serviceRepository.save(new Service(
                "Design & Planning",
                "Comprehensive architectural design and project planning services for all construction needs.",
                "fas fa-drafting-compass"
            ));
        }
        
        // Initialize projects if empty
        if (projectRepository.count() == 0) {
            projectRepository.save(new Project(
                "Modern Residential Complex",
                "A contemporary residential development featuring 50 luxury apartments with modern amenities and sustainable design.",
                "fas fa-building",
                "Residential,Luxury,Modern",
                "Completed"
            ));
            
            projectRepository.save(new Project(
                "Commercial Office Building",
                "A 15-story commercial complex with state-of-the-art facilities, designed for maximum efficiency and employee comfort.",
                "fas fa-city",
                "Commercial,Office,High-rise",
                "In Progress"
            ));
            
            projectRepository.save(new Project(
                "Heritage Renovation Project",
                "Restoration and modernization of a historic building while preserving its architectural heritage and cultural significance.",
                "fas fa-monument",
                "Renovation,Heritage,Restoration",
                "Completed"
            ));
            
            projectRepository.save(new Project(
                "Eco-Friendly Housing",
                "Sustainable residential project featuring green building technologies, solar panels, and rainwater harvesting systems.",
                "fas fa-leaf",
                "Eco-friendly,Sustainable,Green",
                "Planning"
            ));
            
            projectRepository.save(new Project(
                "Shopping Mall Development",
                "A modern shopping complex with retail spaces, entertainment zones, and parking facilities for 500+ vehicles.",
                "fas fa-store",
                "Commercial,Retail,Entertainment",
                "In Progress"
            ));
            
            projectRepository.save(new Project(
                "Industrial Warehouse",
                "Large-scale industrial facility designed for manufacturing and storage with advanced logistics infrastructure.",
                "fas fa-warehouse",
                "Industrial,Manufacturing,Logistics",
                "Completed"
            ));
        }
    }
}
