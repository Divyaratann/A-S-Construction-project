package com.asconstruction.repository;

import com.asconstruction.model.Contact;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.Query;
import org.springframework.stereotype.Repository;
import java.util.List;

@Repository
public interface ContactRepository extends JpaRepository<Contact, Long> {
    
    List<Contact> findAllByOrderByCreatedAtDesc();
    
    @Query("SELECT c.service, COUNT(c) FROM Contact c GROUP BY c.service")
    List<Object[]> findContactCountByService();
    
    @Query("SELECT c.status, COUNT(c) FROM Contact c GROUP BY c.status")
    List<Object[]> findContactCountByStatus();
}
