using Microsoft.EntityFrameworkCore;
using ASConstruction.API.Models;

namespace ASConstruction.API.Data
{
    public class ConstructionDbContext : DbContext
    {
        public ConstructionDbContext(DbContextOptions<ConstructionDbContext> options) : base(options)
        {
        }

        public DbSet<Contact> Contacts { get; set; }
        public DbSet<Project> Projects { get; set; }
        public DbSet<Service> Services { get; set; }

        protected override void OnModelCreating(ModelBuilder modelBuilder)
        {
            base.OnModelCreating(modelBuilder);

            // Configure Contact entity
            modelBuilder.Entity<Contact>(entity =>
            {
                entity.HasKey(e => e.Id);
                entity.Property(e => e.Name).IsRequired().HasMaxLength(100);
                entity.Property(e => e.Email).IsRequired().HasMaxLength(100);
                entity.Property(e => e.Phone).HasMaxLength(20);
                entity.Property(e => e.Service).IsRequired().HasMaxLength(50);
                entity.Property(e => e.Message).IsRequired().HasMaxLength(1000);
                entity.Property(e => e.Status).HasMaxLength(20).HasDefaultValue("New");
                entity.Property(e => e.CreatedAt).HasDefaultValueSql("datetime('now')");
            });

            // Configure Project entity
            modelBuilder.Entity<Project>(entity =>
            {
                entity.HasKey(e => e.Id);
                entity.Property(e => e.Title).IsRequired().HasMaxLength(200);
                entity.Property(e => e.Description).IsRequired().HasMaxLength(1000);
                entity.Property(e => e.ImageUrl).HasMaxLength(500);
                entity.Property(e => e.Tags).HasMaxLength(200);
                entity.Property(e => e.Status).IsRequired().HasMaxLength(50);
                entity.Property(e => e.CreatedAt).HasDefaultValueSql("datetime('now')");
            });

            // Configure Service entity
            modelBuilder.Entity<Service>(entity =>
            {
                entity.HasKey(e => e.Id);
                entity.Property(e => e.Name).IsRequired().HasMaxLength(100);
                entity.Property(e => e.Description).IsRequired().HasMaxLength(500);
                entity.Property(e => e.Icon).HasMaxLength(50);
                entity.Property(e => e.CreatedAt).HasDefaultValueSql("datetime('now')");
            });

            // Seed data
            SeedData(modelBuilder);
        }

        private void SeedData(ModelBuilder modelBuilder)
        {
            // Seed Services
            modelBuilder.Entity<Service>().HasData(
                new Service
                {
                    Id = 1,
                    Name = "Residential Construction",
                    Description = "Custom homes, renovations, and residential developments with attention to detail and quality craftsmanship.",
                    Icon = "fas fa-home",
                    CreatedAt = DateTime.UtcNow
                },
                new Service
                {
                    Id = 2,
                    Name = "Commercial Construction",
                    Description = "Office buildings, retail spaces, and commercial complexes designed for functionality and efficiency.",
                    Icon = "fas fa-building",
                    CreatedAt = DateTime.UtcNow
                },
                new Service
                {
                    Id = 3,
                    Name = "Renovation & Remodeling",
                    Description = "Transform existing spaces with our expert renovation services and modern design solutions.",
                    Icon = "fas fa-tools",
                    CreatedAt = DateTime.UtcNow
                },
                new Service
                {
                    Id = 4,
                    Name = "Design & Planning",
                    Description = "Comprehensive architectural design and project planning services for all construction needs.",
                    Icon = "fas fa-drafting-compass",
                    CreatedAt = DateTime.UtcNow
                }
            );

            // Seed Projects
            modelBuilder.Entity<Project>().HasData(
                new Project
                {
                    Id = 1,
                    Title = "Modern Residential Complex",
                    Description = "A contemporary residential development featuring 50 luxury apartments with modern amenities and sustainable design.",
                    ImageUrl = "fas fa-building",
                    Tags = "Residential,Luxury,Modern",
                    Status = "Completed",
                    CreatedAt = DateTime.UtcNow
                },
                new Project
                {
                    Id = 2,
                    Title = "Commercial Office Building",
                    Description = "A 15-story commercial complex with state-of-the-art facilities, designed for maximum efficiency and employee comfort.",
                    ImageUrl = "fas fa-city",
                    Tags = "Commercial,Office,High-rise",
                    Status = "In Progress",
                    CreatedAt = DateTime.UtcNow
                },
                new Project
                {
                    Id = 3,
                    Title = "Heritage Renovation Project",
                    Description = "Restoration and modernization of a historic building while preserving its architectural heritage and cultural significance.",
                    ImageUrl = "fas fa-monument",
                    Tags = "Renovation,Heritage,Restoration",
                    Status = "Completed",
                    CreatedAt = DateTime.UtcNow
                },
                new Project
                {
                    Id = 4,
                    Title = "Eco-Friendly Housing",
                    Description = "Sustainable residential project featuring green building technologies, solar panels, and rainwater harvesting systems.",
                    ImageUrl = "fas fa-leaf",
                    Tags = "Eco-friendly,Sustainable,Green",
                    Status = "Planning",
                    CreatedAt = DateTime.UtcNow
                },
                new Project
                {
                    Id = 5,
                    Title = "Shopping Mall Development",
                    Description = "A modern shopping complex with retail spaces, entertainment zones, and parking facilities for 500+ vehicles.",
                    ImageUrl = "fas fa-store",
                    Tags = "Commercial,Retail,Entertainment",
                    Status = "In Progress",
                    CreatedAt = DateTime.UtcNow
                },
                new Project
                {
                    Id = 6,
                    Title = "Industrial Warehouse",
                    Description = "Large-scale industrial facility designed for manufacturing and storage with advanced logistics infrastructure.",
                    ImageUrl = "fas fa-warehouse",
                    Tags = "Industrial,Manufacturing,Logistics",
                    Status = "Completed",
                    CreatedAt = DateTime.UtcNow
                }
            );
        }
    }
}
