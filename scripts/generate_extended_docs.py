#!/usr/bin/env python3
"""
Generate 100+ comprehensive company documentation PDFs with images, tables, and rich content.
Includes policies, guides, FAQs, procedures, and technical documentation.
"""

import os
import random
from datetime import datetime, timedelta
from reportlab.lib.pagesizes import letter, A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, Table, TableStyle, Image
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT, TA_JUSTIFY
from reportlab.pdfgen import canvas
from PIL import Image as PILImage
from io import BytesIO
import io

# Create output directory
DOCS_DIR = "/Users/harsh/Documents/Personal/Projects/agentic-ai/support-agent/company_docs"
os.makedirs(DOCS_DIR, exist_ok=True)

# Generate a simple image with PIL
def create_sample_image(filename, title, color=(100, 150, 200)):
    """Create a simple PNG image for embedding in PDFs"""
    img = PILImage.new('RGB', (400, 200), color=color)
    img.save(filename)
    return filename

# Document categories and templates
CATEGORIES = {
    "policies": {
        "templates": [
            {"name": "Privacy Policy", "sections": ["Introduction", "Data Collection", "User Rights", "Security Measures", "Contact Information"]},
            {"name": "Terms of Service", "sections": ["Acceptance of Terms", "Restrictions", "Liability", "Modifications", "Termination"]},
            {"name": "Acceptable Use Policy", "sections": ["Permitted Use", "Prohibited Activities", "Enforcement", "Violations", "Appeals"]},
            {"name": "Data Protection Policy", "sections": ["Data Classification", "Storage Requirements", "Access Control", "Retention", "Disposal"]},
            {"name": "Security Policy", "sections": ["Password Policy", "Access Control", "Incident Response", "Audit", "Training"]},
            {"name": "Return and Exchange Policy", "sections": ["Return Window", "Conditions", "Process", "Refunds", "Exceptions"]},
            {"name": "Warranty Policy", "sections": ["Coverage", "Duration", "Limitations", "Claims Process", "Exclusions"]},
            {"name": "Cookie Policy", "sections": ["Cookie Types", "Usage", "Tracking", "User Consent", "Management"]},
        ]
    },
    "guides": {
        "templates": [
            {"name": "Getting Started Guide", "sections": ["Installation", "Configuration", "First Steps", "Common Tasks", "Troubleshooting"]},
            {"name": "User Manual", "sections": ["Overview", "Features", "Navigation", "Advanced Features", "Tips & Tricks"]},
            {"name": "Administrator Guide", "sections": ["System Requirements", "Installation", "Configuration", "Maintenance", "Backup"]},
            {"name": "Integration Guide", "sections": ["API Overview", "Authentication", "Endpoints", "Examples", "Rate Limits"]},
            {"name": "Best Practices Guide", "sections": ["Planning", "Implementation", "Optimization", "Monitoring", "Maintenance"]},
            {"name": "Migration Guide", "sections": ["Prerequisites", "Planning", "Execution", "Testing", "Rollback"]},
            {"name": "Troubleshooting Guide", "sections": ["Common Issues", "Diagnostics", "Solutions", "Prevention", "Support"]},
        ]
    },
    "procedures": {
        "templates": [
            {"name": "Onboarding Procedure", "sections": ["Preparation", "Welcome", "Setup", "Training", "Evaluation"]},
            {"name": "Incident Response", "sections": ["Detection", "Assessment", "Response", "Recovery", "Review"]},
            {"name": "Change Management", "sections": ["Planning", "Testing", "Approval", "Implementation", "Validation"]},
            {"name": "Deployment Procedure", "sections": ["Pre-deployment", "Staging", "Testing", "Production", "Rollback"]},
            {"name": "Maintenance Procedure", "sections": ["Scheduling", "Backup", "Updates", "Verification", "Documentation"]},
            {"name": "Release Management", "sections": ["Planning", "Build", "Testing", "Deployment", "Monitoring"]},
            {"name": "Access Control Procedure", "sections": ["Request", "Approval", "Provisioning", "Verification", "Revocation"]},
            {"name": "Escalation Procedure", "sections": ["Triggers", "Levels", "Communication", "Resolution", "Review"]},
        ]
    },
    "technical": {
        "templates": [
            {"name": "API Reference", "sections": ["Authentication", "Endpoints", "Request Format", "Response Format", "Error Codes"]},
            {"name": "Architecture Document", "sections": ["Overview", "Components", "Data Flow", "Scalability", "Security"]},
            {"name": "Database Schema", "sections": ["Tables", "Relationships", "Indexes", "Performance", "Backup"]},
            {"name": "System Design", "sections": ["Requirements", "Design", "Implementation", "Testing", "Deployment"]},
            {"name": "Infrastructure Guide", "sections": ["Servers", "Networking", "Storage", "Monitoring", "Disaster Recovery"]},
            {"name": "Security Architecture", "sections": ["Threat Model", "Controls", "Authentication", "Encryption", "Audit"]},
            {"name": "Performance Tuning", "sections": ["Profiling", "Optimization", "Caching", "Scaling", "Monitoring"]},
            {"name": "Disaster Recovery Plan", "sections": ["Recovery Objectives", "Backup Strategy", "Testing", "Communication", "Review"]},
        ]
    },
    "faq": {
        "templates": [
            {"name": "General FAQ", "sections": ["What is this?", "How do I start?", "What are the requirements?", "How do I get support?", "What are the limitations?"]},
            {"name": "Technical FAQ", "sections": ["System Requirements", "Compatibility", "Performance", "Security", "Troubleshooting"]},
            {"name": "Billing FAQ", "sections": ["Pricing", "Discounts", "Invoicing", "Payment Methods", "Refunds"]},
            {"name": "Account FAQ", "sections": ["Registration", "Login", "Profile", "Security", "Deactivation"]},
            {"name": "Support FAQ", "sections": ["Contact Methods", "Response Time", "SLA", "Escalation", "Feedback"]},
            {"name": "Feature FAQ", "sections": ["Feature Overview", "Usage", "Limitations", "Updates", "Roadmap"]},
            {"name": "Integration FAQ", "sections": ["Available Integrations", "Setup", "Configuration", "Troubleshooting", "Support"]},
            {"name": "Mobile FAQ", "sections": ["App Availability", "Features", "Performance", "Offline Mode", "Support"]},
        ]
    },
    "product": {
        "templates": [
            {"name": "Product Overview", "sections": ["Introduction", "Features", "Benefits", "Use Cases", "Future Roadmap"]},
            {"name": "Feature Documentation", "sections": ["Feature Overview", "How to Use", "Examples", "Limitations", "Best Practices"]},
            {"name": "Release Notes", "sections": ["New Features", "Improvements", "Bug Fixes", "Known Issues", "Upgrade Path"]},
            {"name": "Product Roadmap", "sections": ["Current Version", "Q1 Plans", "Q2 Plans", "Long-term Vision", "Community Feedback"]},
            {"name": "Comparison Guide", "sections": ["vs Competitor A", "vs Competitor B", "Feature Matrix", "Pricing", "ROI"]},
            {"name": "Use Cases", "sections": ["Enterprise Use", "SMB Use", "Startup Use", "Industry Solutions", "Success Stories"]},
            {"name": "Pricing Guide", "sections": ["Plans", "Features", "Discounts", "Enterprise Options", "Support Tiers"]},
        ]
    },
    "training": {
        "templates": [
            {"name": "Training Manual", "sections": ["Course Overview", "Learning Objectives", "Modules", "Exercises", "Assessment"]},
            {"name": "Quick Start Tutorial", "sections": ["Prerequisites", "Setup", "Step 1", "Step 2", "Next Steps"]},
            {"name": "Video Guide Transcript", "sections": ["Introduction", "Part 1", "Part 2", "Part 3", "Conclusion"]},
            {"name": "Certification Guide", "sections": ["Eligibility", "Prerequisites", "Exam Format", "Study Materials", "Resources"]},
            {"name": "Workshop Materials", "sections": ["Agenda", "Prerequisites", "Exercises", "Solutions", "Resources"]},
            {"name": "Advanced Training", "sections": ["Prerequisites", "Topics", "Hands-on", "Case Studies", "Resources"]},
            {"name": "Instructor Guide", "sections": ["Course Overview", "Teaching Tips", "Time Management", "Q&A", "Assessment"]},
        ]
    },
    "legal": {
        "templates": [
            {"name": "License Agreement", "sections": ["Grant of License", "Restrictions", "Intellectual Property", "Limitation of Liability", "Termination"]},
            {"name": "Warranty Statement", "sections": ["AS-IS Provision", "Disclaimers", "Limitations", "Remedies", "Duration"]},
            {"name": "Service Level Agreement", "sections": ["Service Description", "Availability", "Support", "Remedies", "Escalation"]},
            {"name": "Compliance Document", "sections": ["Standards", "Requirements", "Audit", "Certification", "Maintenance"]},
            {"name": "GDPR Compliance", "sections": ["Personal Data", "Processing", "Rights", "Retention", "Contact"]},
            {"name": "Terms and Conditions", "sections": ["Agreement", "Services", "Fees", "Termination", "Disputes"]},
            {"name": "Intellectual Property", "sections": ["Ownership", "Usage Rights", "Trademarks", "Copyrights", "Infringement"]},
        ]
    },
    "operational": {
        "templates": [
            {"name": "Daily Operations", "sections": ["Morning Checklist", "Monitoring", "Alerts", "Evening Review", "Reporting"]},
            {"name": "Quarterly Business Review", "sections": ["Performance Metrics", "Goals", "Achievements", "Challenges", "Plan"]},
            {"name": "Budget Planning", "sections": ["Forecast", "Allocation", "Approval", "Tracking", "Adjustment"]},
            {"name": "Risk Management", "sections": ["Risk Assessment", "Mitigation", "Monitoring", "Response", "Review"]},
            {"name": "Performance Metrics", "sections": ["KPIs", "Tracking", "Analysis", "Targets", "Improvement"]},
            {"name": "Capacity Planning", "sections": ["Current State", "Forecasting", "Requirements", "Investments", "Monitoring"]},
            {"name": "Vendor Management", "sections": ["Selection", "Contracts", "Performance", "Disputes", "Renewal"]},
            {"name": "Quality Assurance", "sections": ["Standards", "Testing", "Metrics", "Improvement", "Certification"]},
        ]
    },
    "marketing": {
        "templates": [
            {"name": "Marketing Strategy", "sections": ["Overview", "Target Audience", "Channels", "Messaging", "Metrics"]},
            {"name": "Social Media Guidelines", "sections": ["Brand Voice", "Posting Guidelines", "Engagement", "Crisis Management", "Metrics"]},
            {"name": "Campaign Planning", "sections": ["Objectives", "Target Audience", "Tactics", "Budget", "Timeline"]},
            {"name": "Content Strategy", "sections": ["Audience", "Pillars", "Format", "Distribution", "Measurement"]},
            {"name": "Brand Guidelines", "sections": ["Logo", "Colors", "Typography", "Imagery", "Voice"]},
            {"name": "Email Marketing", "sections": ["Strategy", "Templates", "Segmentation", "Analytics", "Compliance"]},
            {"name": "SEO and SEM", "sections": ["Keywords", "Strategy", "Implementation", "Monitoring", "ROI"]},
            {"name": "Partnership Program", "sections": ["Overview", "Benefits", "Requirements", "Process", "Support"]},
        ]
    },
}

def generate_sample_table():
    """Generate a sample table data"""
    headers = ["Item", "Q1", "Q2", "Q3", "Q4", "Total"]
    data = [
        headers,
        ["Revenue", "$50K", "$75K", "$85K", "$100K", "$310K"],
        ["Expenses", "$30K", "$40K", "$45K", "$50K", "$165K"],
        ["Profit", "$20K", "$35K", "$40K", "$50K", "$145K"],
        ["Growth %", "10%", "15%", "12%", "20%", "14.25%"],
    ]
    return data

def generate_pdf_with_content(filename, doc_name, category, template):
    """Generate a comprehensive PDF document with tables, images, and formatted content"""
    
    # Create temporary image
    img_path = f"/tmp/sample_chart_{random.randint(1000, 9999)}.png"
    colors_list = [(100, 150, 200), (150, 100, 200), (200, 150, 100), (100, 200, 150)]
    create_sample_image(img_path, doc_name, random.choice(colors_list))
    
    # Create PDF
    doc = SimpleDocTemplate(filename, pagesize=letter)
    story = []
    styles = getSampleStyleSheet()
    
    # Custom styles
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=24,
        textColor=colors.HexColor('#1f4788'),
        spaceAfter=12,
        alignment=TA_CENTER,
        fontName='Helvetica-Bold'
    )
    
    heading_style = ParagraphStyle(
        'CustomHeading',
        parent=styles['Heading2'],
        fontSize=14,
        textColor=colors.HexColor('#2d5aa3'),
        spaceAfter=10,
        spaceBefore=10,
        fontName='Helvetica-Bold'
    )
    
    body_style = ParagraphStyle(
        'CustomBody',
        parent=styles['BodyText'],
        fontSize=11,
        alignment=TA_JUSTIFY,
        spaceAfter=10,
    )
    
    # Title
    story.append(Paragraph(doc_name, title_style))
    story.append(Spacer(1, 0.3*inch))
    
    # Document metadata
    metadata_data = [
        ["Document Type:", category.title()],
        ["Created:", datetime.now().strftime("%B %d, %Y")],
        ["Version:", "1.0"],
        ["Status:", "Active"],
    ]
    
    metadata_table = Table(metadata_data, colWidths=[2*inch, 3*inch])
    metadata_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (0, -1), colors.HexColor('#e8f0f7')),
        ('TEXTCOLOR', (0, 0), (-1, -1), colors.black),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 10),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
        ('TOPPADDING', (0, 0), (-1, -1), 8),
        ('GRID', (0, 0), (-1, -1), 1, colors.HexColor('#cccccc')),
    ]))
    story.append(metadata_table)
    story.append(Spacer(1, 0.2*inch))
    
    # Content sections
    for section in template["sections"]:
        story.append(Paragraph(section, heading_style))
        
        # Add sample content paragraph
        content = f"{section} is an important aspect of our documentation. This section provides comprehensive information about {section.lower()}, including best practices, requirements, and implementation guidelines. Organizations should carefully review and follow the recommendations outlined in this section to ensure compliance and optimal performance."
        story.append(Paragraph(content, body_style))
        
        # Add a table (every other section)
        if template["sections"].index(section) % 2 == 0:
            story.append(Spacer(1, 0.15*inch))
            
            table_data = generate_sample_table()
            table = Table(table_data, colWidths=[1.5*inch] * len(table_data[0]))
            table.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#2d5aa3')),
                ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                ('FONTSIZE', (0, 0), (-1, 0), 10),
                ('BOTTOMPADDING', (0, 0), (-1, 0), 10),
                ('TOPPADDING', (0, 0), (-1, 0), 10),
                ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
                ('GRID', (0, 0), (-1, -1), 1, colors.black),
                ('FONTSIZE', (0, 1), (-1, -1), 9),
                ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f0f0f0')]),
            ]))
            story.append(table)
        
        story.append(Spacer(1, 0.1*inch))
    
    # Add image
    story.append(PageBreak())
    story.append(Paragraph("Visual Reference", heading_style))
    story.append(Spacer(1, 0.1*inch))
    
    try:
        img = Image(img_path, width=5*inch, height=2.5*inch)
        story.append(img)
    except Exception as e:
        story.append(Paragraph(f"[Chart/Image: {doc_name}]", body_style))
    
    story.append(Spacer(1, 0.2*inch))
    
    # Footer
    story.append(Spacer(1, 0.3*inch))
    footer_text = f"Document: {doc_name} | Category: {category} | Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
    story.append(Paragraph(footer_text, ParagraphStyle('Footer', parent=styles['Normal'], fontSize=8, textColor=colors.grey)))
    
    # Build PDF
    doc.build(story)
    
    # Cleanup temporary image
    try:
        os.remove(img_path)
    except:
        pass

def main():
    """Generate all documents"""
    print("🚀 Generating 100+ company documentation PDFs...")
    print(f"📁 Output directory: {DOCS_DIR}\n")
    
    doc_count = 0
    
    for category, content_info in CATEGORIES.items():
        print(f"📚 Category: {category.title()}")
        templates = content_info["templates"]
        
        for template in templates:
            doc_name = template["name"]
            
            # Generate base document
            filename = os.path.join(DOCS_DIR, f"{doc_count + 1:03d}_{category}_{doc_name.lower().replace(' ', '_')}.pdf")
            
            try:
                generate_pdf_with_content(filename, doc_name, category, template)
                doc_count += 1
                print(f"   ✅ Created: {doc_name}")
            except Exception as e:
                print(f"   ❌ Failed: {doc_name} - {str(e)}")
            
            # Generate 2 variations per template (different versions/updates)
            if random.random() > 0.3:  # 70% chance of variations
                version = "v2 - Updated"
                filename_v2 = os.path.join(DOCS_DIR, f"{doc_count + 1:03d}_{category}_{doc_name.lower().replace(' ', '_')}_v2.pdf")
                
                try:
                    doc_name_v2 = f"{doc_name} - {version}"
                    generate_pdf_with_content(filename_v2, doc_name_v2, category, template)
                    doc_count += 1
                    print(f"   ✅ Created: {doc_name} (Version 2)")
                except Exception as e:
                    print(f"   ❌ Failed: {doc_name} v2 - {str(e)}")
    
    # Generate additional miscellaneous documents
    misc_docs = [
        "Emergency Contact List",
        "Company Organization Chart",
        "Disaster Recovery Plan",
        "Business Continuity Plan",
        "Vendor Management Process",
        "Procurement Policy",
        "IT Security Standards",
        "Environmental Policy",
        "Diversity and Inclusion Statement",
        "Corporate Social Responsibility",
        "Quality Assurance Process",
        "Performance Review Process",
        "Compensation and Benefits",
        "Employee Handbook",
        "Code of Conduct",
        "Whistleblower Policy",
        "Anti-Corruption Policy",
        "Conflict of Interest Policy",
        "Document Management Policy",
        "Records Retention Schedule",
        "Succession Planning",
        "Leadership Development",
        "Innovation Process",
        "Sustainability Report",
        "Annual Report",
        "Financial Statements",
        "Audit Report",
        "Compliance Checklist",
        "Security Audit",
        "Business Impact Analysis",
        "Customer Service Standards",
        "Team Building Guidelines",
        "Remote Work Policy",
        "Flexible Hours Policy",
        "Travel Reimbursement",
        "Expense Policy",
        "Conference Attendance",
        "Professional Development",
        "Mentorship Program",
        "Internship Program",
        "Graduate Program",
        "Apprenticeship Program",
        "Scholarship Program",
        "Community Outreach",
        "Volunteering Program",
        "Wellness Program",
        "Mental Health Resources",
        "Career Advancement",
        "Promotion Criteria",
        "Salary Review",
        "Bonus Structure",
        "Stock Options",
        "Retirement Benefits",
        "Insurance Coverage",
        "Disability Benefits",
        "Medical Leave",
        "Maternity Leave",
        "Paternity Leave",
        "Sabbatical Policy",
    ]
    
    print(f"\n📄 Category: Miscellaneous")
    for misc_doc in misc_docs:
        filename = os.path.join(DOCS_DIR, f"{doc_count + 1:03d}_misc_{misc_doc.lower().replace(' ', '_')}.pdf")
        
        try:
            template = {"name": misc_doc, "sections": ["Overview", "Details", "Implementation", "Compliance", "Contact"]}
            generate_pdf_with_content(filename, misc_doc, "miscellaneous", template)
            doc_count += 1
            print(f"   ✅ Created: {misc_doc}")
        except Exception as e:
            print(f"   ❌ Failed: {misc_doc} - {str(e)}")
    
    print(f"\n" + "="*60)
    print(f"✨ SUCCESS! Generated {doc_count} PDF documents")
    print(f"📂 Location: {DOCS_DIR}")
    print(f"📊 Documents created:")
    
    # Count by category
    for category in CATEGORIES.keys():
        count = len([f for f in os.listdir(DOCS_DIR) if f.startswith(tuple(str(i) for i in range(10))) and category in f])
        if count > 0:
            print(f"   • {category.title()}: {count} documents")
    
    total_size = sum(os.path.getsize(os.path.join(DOCS_DIR, f)) for f in os.listdir(DOCS_DIR) if f.endswith('.pdf'))
    print(f"\n💾 Total size: {total_size / (1024*1024):.2f} MB")
    print(f"📈 Average size per document: {(total_size / doc_count) / 1024:.2f} KB")

if __name__ == "__main__":
    main()
