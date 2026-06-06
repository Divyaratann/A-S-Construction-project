package com.asconstruction.service;

import com.asconstruction.model.Project;
import com.asconstruction.repository.ProjectRepository;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.util.HashMap;
import java.util.List;
import java.util.Map;
import java.util.Optional;

@Service
@Transactional
public class ProjectService {
    
    @Autowired
    private ProjectRepository projectRepository;
    
    public List<Project> getAllProjects() {
        return projectRepository.findAllByOrderByCreatedAtDesc();
    }
    
    public Project getProjectById(Long id) {
        Optional<Project> project = projectRepository.findById(id);
        return project.orElse(null);
    }
    
    public Project createProject(Project project) {
        return projectRepository.save(project);
    }
    
    public boolean updateProject(Project project) {
        Optional<Project> existingProjectOpt = projectRepository.findById(project.getId());
        if (existingProjectOpt.isPresent()) {
            Project existingProject = existingProjectOpt.get();
            existingProject.setTitle(project.getTitle());
            existingProject.setDescription(project.getDescription());
            existingProject.setImageUrl(project.getImageUrl());
            existingProject.setTags(project.getTags());
            existingProject.setStatus(project.getStatus());
            projectRepository.save(existingProject);
            return true;
        }
        return false;
    }
    
    public boolean deleteProject(Long id) {
        Optional<Project> project = projectRepository.findById(id);
        if (project.isPresent()) {
            projectRepository.delete(project.get());
            return true;
        }
        return false;
    }
    
    public Map<String, Object> getProjectStats() {
        Map<String, Object> stats = new HashMap<>();
        
        // Total projects
        long totalProjects = projectRepository.count();
        stats.put("totalProjects", totalProjects);
        
        // Projects by status
        List<Object[]> projectsByStatus = projectRepository.findProjectCountByStatus();
        Map<String, Long> statusStats = new HashMap<>();
        for (Object[] result : projectsByStatus) {
            statusStats.put((String) result[0], (Long) result[1]);
        }
        stats.put("projectsByStatus", statusStats);
        
        return stats;
    }
}
