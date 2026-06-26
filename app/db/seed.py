from app.db.database import SessionLocal
from app.models.portfolio_models import Project, Skill, Experience, Hero, Role, Stat
import json


def seed_data():
    db = SessionLocal()
    try:
        # ── Hero ──────────────────────────────────────────────────────────
        if db.query(Hero).count() == 0:
            db.add(Hero(
                tag="Open to new opportunities",
                first_name="Kishore",
                last_name="Kubendra",
                description=(
                    "Results-driven Java Backend Developer building secure, scalable "
                    "RESTful microservices with Spring Boot — JWT-secured APIs, "
                    "MySQL-backed data layers, and multi-service architectures "
                    "coordinated through Eureka service discovery."
                ),
            ))

        # ── Roles (rotating hero text) ───────────────────────────────────
        if db.query(Role).count() == 0:
            roles = [
                Role(title="Java Backend Developer", order=1, is_active=True),
                Role(title="Spring Boot Developer",  order=2, is_active=True),
                Role(title="Microservices Engineer", order=3, is_active=True),
            ]
            db.add_all(roles)

        # ── Stats (hero metrics) ──────────────────────────────────────────
        if db.query(Stat).count() == 0:
            stats = [
                Stat(num="11+", label="Months in Production",       order=1),
                Stat(num="15+", label="REST API Endpoints Shipped", order=2),
                Stat(num="30%", label="Faster API Response Times",  order=3),
            ]
            db.add_all(stats)

        # ── Projects ───────────────────────────────────────────────────────
        if db.query(Project).count() == 0:
            projects = [
                Project(
                    title="E-Commerce Platform — Microservices Backend",
                    description="Multi-service e-commerce backend split into independently deployable microservices, with JWT-secured APIs and dynamic service discovery.",
                    tech_stack=json.dumps(["Spring Boot", "Eureka", "JWT", "MySQL", "RestTemplate"]),
                    duration="Personal project",
                    highlights=json.dumps([
                        "Designed 4 independently deployable microservices (user, product, order, notification), handling 100+ simulated concurrent requests",
                        "Implemented JWT-based authentication and authorization across all services, with token refresh and expiry handling",
                        "Integrated Eureka service discovery for dynamic service registration, enabling zero-downtime deployments between services",
                        "Used RestTemplate for inter-service communication, reducing direct coupling and enabling independent scaling"
                    ]),
                    category="personal",
                    live_url=None,
                    github_url=None,
                ),
                Project(
                    title="Library Management System — REST API",
                    description="Full-featured Library Management REST API covering books, authors, users, borrowing, and returns, with concurrency-safe availability tracking.",
                    tech_stack=json.dumps(["Spring Boot", "Spring Data JPA", "Hibernate", "MySQL", "Swagger/OpenAPI"]),
                    duration="Personal project",
                    highlights=json.dumps([
                        "20+ endpoints covering books, authors, users, borrow records, and return management",
                        "Modeled one-to-many relationships (authors-to-books, users-to-borrows) with referential integrity via Spring Data JPA & Hibernate",
                        "Built concurrency-safe book availability tracking using database-level locking, eliminating double-borrow issues under concurrent sessions",
                        "Documented all API endpoints with Swagger/OpenAPI for easy onboarding and testing by collaborators"
                    ]),
                    category="personal",
                    live_url=None,
                    github_url=None,
                ),
            ]
            db.add_all(projects)

        # ── Skills ─────────────────────────────────────────────────────────
        if db.query(Skill).count() == 0:
            skills = [
                Skill(category="Languages",    name="Java",                      proficiency=85, icon="☕"),
                Skill(category="Frameworks",   name="Spring Boot",               proficiency=90, icon="🌱"),
                Skill(category="Frameworks",   name="Spring Security",           proficiency=75, icon="🔐"),
                Skill(category="Frameworks",   name="Spring Data JPA",           proficiency=80, icon="🗃️"),
                Skill(category="Frameworks",   name="Hibernate",                 proficiency=75, icon="🧩"),
                Skill(category="API & Auth",   name="RESTful APIs",              proficiency=90, icon="🔗"),
                Skill(category="API & Auth",   name="JWT Authentication",        proficiency=85, icon="🔑"),
                Skill(category="API & Auth",   name="Swagger / OpenAPI",         proficiency=75, icon="📘"),
                Skill(category="Database",     name="MySQL",                     proficiency=85, icon="🗄️"),
                Skill(category="Architecture", name="Microservices",             proficiency=75, icon="🧱"),
                Skill(category="Architecture", name="Eureka Service Discovery",  proficiency=70, icon="🧭"),
                Skill(category="Tools",        name="Git",                       proficiency=85, icon="🛠"),
                Skill(category="Tools",        name="Postman",                   proficiency=85, icon="📮"),
            ]
            db.add_all(skills)

        # ── Experiences ──────────────────────────────────────────────────────
        if db.query(Experience).count() == 0:
            experiences = [
                Experience(
                    role="Java Backend Developer",
                    company="OASYS Cybernetics Pvt. Ltd.",
                    location="Trichy, Tamil Nadu",
                    start_date="June 2025",
                    end_date=None,
                    current=True,
                    bullets=json.dumps([
                        "Built and maintained 15+ RESTful API endpoints for a GatePass Management System, handling gate pass creation, multi-level approvals, and real-time status tracking for 200+ daily transactions",
                        "Implemented role-based JWT authentication and authorization, reducing unauthorized access incidents to zero since deployment",
                        "Optimized MySQL queries and database schema, improving API response times by ~30% for high-frequency endpoints",
                        "Contributed to debugging and performance tuning of backend modules, reducing the reported bug backlog by 40% within 2 months",
                        "Collaborated in a 5-member Agile team following sprint cycles, daily standups, and code review practices"
                    ]),
                ),
                Experience(
                    role="Java Intern",
                    company="OASYS Cybernetics Pvt. Ltd.",
                    location="Trichy, Tamil Nadu",
                    start_date="March 2025",
                    end_date="June 2025",
                    current=False,
                    bullets=json.dumps([
                        "Completed a structured 3-month internship focused on Java backend development, building foundational skills in core Java, OOP principles, and SDLC practices",
                        "Assisted in developing and testing 5+ backend components including basic CRUD API endpoints and MySQL database interactions",
                        "Gained hands-on exposure to the Spring Boot framework, RESTful API design patterns, and Git version control in a production team setting"
                    ]),
                ),
            ]
            db.add_all(experiences)

        db.commit()
    finally:
        db.close()
