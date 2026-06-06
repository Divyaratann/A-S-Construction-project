using Microsoft.AspNetCore.Mvc;
using ASConstruction.API.Data;
using ASConstruction.API.Models;
using ASConstruction.API.Services;
using Microsoft.EntityFrameworkCore;

namespace ASConstruction.API.Controllers
{
    [ApiController]
    [Route("api/[controller]")]
    public class ContactController : ControllerBase
    {
        private readonly IContactService _contactService;
        private readonly IEmailService _emailService;
        private readonly ILogger<ContactController> _logger;

        public ContactController(
            IContactService contactService,
            IEmailService emailService,
            ILogger<ContactController> logger)
        {
            _contactService = contactService;
            _emailService = emailService;
            _logger = logger;
        }

        [HttpPost]
        public async Task<IActionResult> SubmitContact([FromBody] Contact contact)
        {
            try
            {
                if (!ModelState.IsValid)
                {
                    return BadRequest(ModelState);
                }

                var result = await _contactService.CreateContactAsync(contact);
                
                // Send email notification
                await _emailService.SendContactNotificationAsync(contact);

                _logger.LogInformation("Contact form submitted successfully: {ContactId}", result.Id);

                return CreatedAtAction(nameof(GetContact), new { id = result.Id }, result);
            }
            catch (Exception ex)
            {
                _logger.LogError(ex, "Error processing contact form submission");
                return StatusCode(500, new { error = "Internal server error" });
            }
        }

        [HttpGet("{id}")]
        public async Task<IActionResult> GetContact(int id)
        {
            try
            {
                var contact = await _contactService.GetContactByIdAsync(id);
                if (contact == null)
                {
                    return NotFound();
                }

                return Ok(contact);
            }
            catch (Exception ex)
            {
                _logger.LogError(ex, "Error retrieving contact {ContactId}", id);
                return StatusCode(500, new { error = "Internal server error" });
            }
        }

        [HttpGet]
        public async Task<IActionResult> GetAllContacts()
        {
            try
            {
                var contacts = await _contactService.GetAllContactsAsync();
                return Ok(contacts);
            }
            catch (Exception ex)
            {
                _logger.LogError(ex, "Error retrieving all contacts");
                return StatusCode(500, new { error = "Internal server error" });
            }
        }

        [HttpPut("{id}/status")]
        public async Task<IActionResult> UpdateContactStatus(int id, [FromBody] UpdateStatusRequest request)
        {
            try
            {
                var success = await _contactService.UpdateContactStatusAsync(id, request.Status);
                if (!success)
                {
                    return NotFound();
                }

                return Ok(new { message = "Contact status updated successfully" });
            }
            catch (Exception ex)
            {
                _logger.LogError(ex, "Error updating contact status for {ContactId}", id);
                return StatusCode(500, new { error = "Internal server error" });
            }
        }

        [HttpGet("stats")]
        public async Task<IActionResult> GetContactStats()
        {
            try
            {
                var stats = await _contactService.GetContactStatsAsync();
                return Ok(stats);
            }
            catch (Exception ex)
            {
                _logger.LogError(ex, "Error retrieving contact statistics");
                return StatusCode(500, new { error = "Internal server error" });
            }
        }
    }

    public class UpdateStatusRequest
    {
        public string Status { get; set; } = string.Empty;
    }
}
