package com.asconstruction.service;

import com.asconstruction.model.Contact;
import com.asconstruction.repository.ContactRepository;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.util.HashMap;
import java.util.List;
import java.util.Map;
import java.util.Optional;

@Service
@Transactional
public class ContactService {
    
    @Autowired
    private ContactRepository contactRepository;
    
    public Contact createContact(Contact contact) {
        return contactRepository.save(contact);
    }
    
    public Contact getContactById(Long id) {
        Optional<Contact> contact = contactRepository.findById(id);
        return contact.orElse(null);
    }
    
    public List<Contact> getAllContacts() {
        return contactRepository.findAllByOrderByCreatedAtDesc();
    }
    
    public boolean updateContactStatus(Long id, String status) {
        Optional<Contact> contactOpt = contactRepository.findById(id);
        if (contactOpt.isPresent()) {
            Contact contact = contactOpt.get();
            contact.setStatus(status);
            contactRepository.save(contact);
            return true;
        }
        return false;
    }
    
    public Map<String, Object> getContactStats() {
        Map<String, Object> stats = new HashMap<>();
        
        // Total contacts
        long totalContacts = contactRepository.count();
        stats.put("totalContacts", totalContacts);
        
        // Contacts by service
        List<Object[]> contactsByService = contactRepository.findContactCountByService();
        Map<String, Long> serviceStats = new HashMap<>();
        for (Object[] result : contactsByService) {
            serviceStats.put((String) result[0], (Long) result[1]);
        }
        stats.put("contactsByService", serviceStats);
        
        // Contacts by status
        List<Object[]> contactsByStatus = contactRepository.findContactCountByStatus();
        Map<String, Long> statusStats = new HashMap<>();
        for (Object[] result : contactsByStatus) {
            statusStats.put((String) result[0], (Long) result[1]);
        }
        stats.put("contactsByStatus", statusStats);
        
        return stats;
    }
}
