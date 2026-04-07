#!/usr/bin/env python3
"""Script to generate sample PDF documents for the knowledge base."""

from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak
from reportlab.lib.units import inch
import os

# Create company_docs directory if it doesn't exist
os.makedirs("company_docs", exist_ok=True)

# Define content for each PDF
documents = {
    "refund_policy.pdf": {
        "title": "Refund Policy",
        "content": """
REFUND POLICY

Last Updated: January 2024

1. GENERAL REFUND TERMS

Our company is committed to customer satisfaction. We offer a 30-day money-back guarantee on all purchases.

2. ELIGIBILITY FOR REFUNDS

- Items must be returned within 30 days of purchase
- Items must be in original condition and packaging
- For digital products: refunds are available within 14 days if not downloaded
- Physical products must not show signs of wear or damage
- All accessories and documentation must be included

3. NON-REFUNDABLE ITEMS

- Clearance or sale items marked "Final Sale"
- Custom orders or personalized products
- Items purchased with promotional gift cards
- Shipping fees (non-refundable unless item is defective)

4. REFUND PROCESS

1. Contact our support team with your order number
2. Provide reason for return
3. Ship item back at your expense (we provide prepaid label for defective items)
4. Upon receipt and inspection, refund is issued within 5-7 business days
5. Refunds are issued to original payment method

5. RETURN SHIPPING

- Standard returns: Customer pays shipping
- Defective items: We provide prepaid shipping label
- Expedited returns available for additional fee

6. PARTIAL REFUNDS

- Items returned without original packaging: 10% deduction
- Items with minor damage: 15-25% deduction
- Items with major damage: Case-by-case evaluation

7. EXCEPTIONS

- Bulk orders: Non-refundable unless defective
- Items damaged during shipping: Full refund after claim investigation
- Items lost in transit: Refund issued upon carrier investigation

8. DIGITAL PRODUCTS

- Software: Refundable only if defective or cannot be installed
- E-books: Refundable within 14 days if unopened
- Online courses: Refundable within 7 days, no access to materials

For questions about our refund policy, contact support@company.com
"""
    },
    "shipping_policy.pdf": {
        "title": "Shipping Policy",
        "content": """
SHIPPING POLICY

Last Updated: February 2024

1. SHIPPING METHODS AVAILABLE

- Standard Shipping (5-7 business days): $5.99
- Express Shipping (2-3 business days): $12.99
- Overnight Shipping (Next business day): $24.99
- Free Shipping: Orders over $100

2. PROCESSING TIME

All orders are processed within 1-2 business days (Monday-Friday, 9 AM - 5 PM EST).

3. DELIVERY TIMEFRAMES

Processing times are not included in shipping estimates:
- Standard: 5-7 business days after shipment
- Express: 2-3 business days after shipment
- Overnight: Next business day after shipment

4. INTERNATIONAL SHIPPING

- Available to 50+ countries
- International shipping: $15.99 - $49.99 depending on destination
- Delivery time: 10-21 business days
- Customs and duties: Customer responsibility
- No signature required for international orders

5. TRACKING

All orders include tracking information sent via email:
- Tracking links are available immediately after shipment
- Real-time updates available at shipping carrier website
- Lost packages investigated after 30 days

6. PACKAGE PROTECTION

- All packages insured up to $300
- Additional insurance available for items over $300
- Damaged items: Contact us within 48 hours of delivery

7. DELIVERY EXCEPTIONS

- Weekend and holiday delivery: Not available
- PO boxes: Standard shipping only
- Military addresses: Available with APO/DPO numbers
- Remote areas: Additional fees may apply

8. LOST OR DAMAGED SHIPMENTS

- Contact support within 48 hours of reported loss
- File claim with carrier if applicable
- Full refund or replacement issued after investigation

9. RETURN SHIPPING

- Return prepaid labels available for defective items
- Customer-initiated returns: Prepaid label available for $3.99
- Signature required on returns over $100

For shipping inquiries, contact shipping@company.com
"""
    },
    "billing_faq.pdf": {
        "title": "Billing FAQ",
        "content": """
BILLING FREQUENTLY ASKED QUESTIONS

Last Updated: March 2024

Q1: What payment methods do you accept?

A: We accept:
- Credit cards (Visa, Mastercard, American Express, Discover)
- PayPal
- Apple Pay
- Google Pay
- Bank transfers (for orders over $500)

Q2: When will I be charged?

A: You will be charged immediately upon order placement. A confirmation email with receipt is sent within 1 minute.

Q3: Are there any hidden fees?

A: No. All fees are disclosed before checkout:
- Product price
- Shipping fee
- Tax (calculated based on location)
- Any applicable service fees

Q4: How do I update my billing address?

A: You can update your billing address:
- From account settings under "Payment Methods"
- Before checkout on the order confirmation page
- Contact billing@company.com for existing orders

Q5: Why was I charged twice?

A: This is typically a pre-authorization hold. Credit cards may show two charges:
- One pending charge (pre-authorization)
- One completed charge (actual transaction)
Pending charges disappear within 24-48 hours.

Q6: How can I get an invoice?

A: Invoices are automatically emailed after purchase. You can also:
- Download from account dashboard under "Orders"
- Request from billing@company.com with order number

Q7: What about subscription billing?

A: Subscriptions renew automatically:
- Billing occurs 24 hours before renewal
- You receive reminder email 7 days before renewal
- Cancel anytime from account settings

Q8: Do you offer refunds on subscription?

A: Subscriptions are refundable within 30 days of purchase if unused. For partially used subscriptions, we offer prorated refunds.

Q9: How is tax calculated?

A: Tax is calculated based on:
- Shipping address
- Product category
- Applicable local tax laws

Q10: Can I change my payment method for a subscription?

A: Yes. Log into your account and go to "Payment Methods" to update billing information.

Q11: What if my payment fails?

A: We'll send retry notifications:
- First attempt: Immediately
- Second attempt: 3 days later
- Third attempt: 5 days later
Account is disabled after 3 failed attempts.

Q12: Do you charge sales tax?

A: Yes, we charge applicable sales tax based on your location. Tax is added at checkout and shown on your receipt.

For billing questions, email billing@company.com or chat with our support team.
"""
    },
    "account_management.pdf": {
        "title": "Account Management",
        "content": """
ACCOUNT MANAGEMENT GUIDE

Last Updated: January 2024

1. CREATING AN ACCOUNT

To create an account:
1. Click "Sign Up" on the homepage
2. Enter email address and create password
3. Verify email address via confirmation link
4. Complete profile information
5. Account is activated immediately

Password requirements:
- Minimum 8 characters
- At least one uppercase letter
- At least one number
- At least one special character (!@#$%^&*)

2. ACCOUNT SECURITY

- Enable Two-Factor Authentication (2FA) for added security
- 2FA options: SMS, Email, Authenticator App
- Change password every 90 days
- Never share your password with anyone

3. PROFILE INFORMATION

Update your profile:
- Log into your account
- Go to "Account Settings"
- Update name, email, phone, address
- Click "Save Changes"

4. PASSWORD RESET

If you forget your password:
1. Click "Forgot Password" on login page
2. Enter your email address
3. Check email for reset link (valid for 24 hours)
4. Create new password
5. Log in with new password

5. TWO-FACTOR AUTHENTICATION

To enable 2FA:
1. Go to Account Settings
2. Select "Security"
3. Choose 2FA method
4. Verify using selected method
5. Save backup codes in secure location

6. EMAIL VERIFICATION

- Verify email address upon account creation
- Email verification link valid for 24 hours
- Resend verification link from login page

7. ACCOUNT DELETION

To delete your account:
1. Go to Account Settings
2. Select "Delete Account"
3. Enter your password for confirmation
4. Confirm deletion (irreversible)
5. All data will be permanently removed within 30 days

8. PRIVACY SETTINGS

Control who can see your information:
- Public profile visibility
- Order history visibility
- Communication preferences
- Data sharing options

9. NOTIFICATION PREFERENCES

Customize notifications:
- Email notifications
- SMS alerts
- Marketing emails
- Product recommendations

10. PAYMENT METHOD MANAGEMENT

Add, update, or remove payment methods:
1. Go to Account Settings
2. Select "Payment Methods"
3. Add new card or update existing
4. Set default payment method
5. Remove old cards anytime

11. ORDER HISTORY

View your orders:
- Access complete order history
- Track order status
- Download invoices
- View shipping information
- Initiate returns or refunds

12. ACCOUNT RECOVERY

If your account is compromised:
1. Use password reset immediately
2. Change security questions
3. Update recovery email/phone
4. Enable 2FA if not already enabled
5. Contact security@company.com for assistance

For account issues, email accounts@company.com
"""
    },
    "technical_troubleshooting.pdf": {
        "title": "Technical Troubleshooting Guide",
        "content": """
TECHNICAL TROUBLESHOOTING GUIDE

Last Updated: March 2024

1. COMMON ISSUES AND SOLUTIONS

ISSUE: Website won't load
SOLUTION:
- Clear browser cache and cookies
- Try different browser (Chrome, Firefox, Safari)
- Check internet connection
- Disable browser extensions temporarily
- Try incognito/private browsing mode

ISSUE: Can't log in to account
SOLUTION:
- Verify email and password are correct
- Check Caps Lock is off
- Clear browser cache
- Use password reset if forgotten
- Disable pop-up blockers

ISSUE: Page loads slowly
SOLUTION:
- Check internet connection speed
- Clear browser cache
- Close unnecessary browser tabs
- Disable browser extensions
- Update your browser to latest version

ISSUE: Payment won't process
SOLUTION:
- Verify card details are correct
- Check card is not expired
- Ensure billing address matches card records
- Disable ad blockers and VPN
- Contact your bank to check for fraud blocks

ISSUE: Order status not updating
SOLUTION:
- Wait 2-4 hours for system to update
- Refresh page or clear cache
- Check spam folder for tracking email
- Contact support with order number

2. BROWSER COMPATIBILITY

Supported browsers:
- Chrome 90+
- Firefox 88+
- Safari 14+
- Edge 90+

Recommended: Chrome or Firefox for best compatibility

3. MOBILE APP ISSUES

ISSUE: App crashes
SOLUTION:
- Force stop the app
- Clear app cache
- Restart device
- Reinstall app from app store

ISSUE: Notifications not working
SOLUTION:
- Check app permissions
- Enable notifications in app settings
- Check device notification settings
- Reinstall app if issue persists

4. NETWORK TROUBLESHOOTING

Check your connection:
- Speed test: speedtest.net
- Recommended minimum: 5 Mbps
- Use wired connection for stable connection
- Check if other devices can access the internet

5. JAVASCRIPT ERRORS

If you see JavaScript errors:
1. Clear browser cache
2. Disable browser extensions
3. Try different browser
4. Contact support if issue persists

6. ACCOUNT ACCESS ISSUES

Can't access your account?
- Try password reset
- Clear browser history/cache
- Disable browser extensions
- Try different browser or device
- Contact support@company.com

7. CHECKOUT PROCESS ISSUES

Problems completing purchase?
- Don't refresh page during checkout
- Ensure JavaScript is enabled
- Accept cookies and allow pop-ups
- Use supported payment method
- Check internet connection stability

8. FILE DOWNLOAD ISSUES

Can't download files?
- Check browser download settings
- Verify pop-ups are allowed
- Try different browser
- Check available disk space
- Download manually from account dashboard

9. API ISSUES (For Developers)

API Connection problems?
- Verify API key is correct
- Check endpoint URL
- Ensure rate limits not exceeded
- Review API documentation
- Check API status page for outages

Rate limits:
- 1000 requests per hour
- 100 concurrent connections

10. GETTING MORE HELP

If issue persists:
1. Check our status page: status.company.com
2. Search knowledge base: help.company.com
3. Contact support: support@company.com
4. Include browser type, OS, and error message

For technical issues, email tech-support@company.com
"""
    },
    "product_manual.pdf": {
        "title": "Product Manual",
        "content": """
PRODUCT MANUAL & USER GUIDE

Last Updated: February 2024

1. GETTING STARTED

Contents of Package:
- Product unit
- USB cable (if applicable)
- User manual
- Warranty card
- Quick start guide

2. INITIAL SETUP

Step 1: Unpack the product carefully
Step 2: Inspect for damage
Step 3: Charge/connect to power (if required)
Step 4: Follow quick start guide
Step 5: Install required software/drivers
Step 6: Activate/register product

3. FEATURES

Main Features:
- High performance processor
- Extended battery life (12+ hours)
- Wireless connectivity
- Touch screen interface
- Cloud synchronization
- Advanced security features

4. HARDWARE SPECIFICATIONS

Processor: Latest generation CPU
RAM: 8GB/16GB options
Storage: 256GB/512GB SSD
Display: 15.6" Full HD (1920x1080)
Battery: 50Wh lithium-ion
Ports: USB-C, USB 3.0, HDMI, 3.5mm jack
Weight: 1.8 kg
Dimensions: 35cm x 24cm x 1.8cm

5. SOFTWARE REQUIREMENTS

Minimum:
- Operating System: Windows 10 or macOS 10.15
- RAM: 4GB
- Disk Space: 500MB free
- Internet: Broadband connection

Recommended:
- Operating System: Windows 11 or macOS 12+
- RAM: 8GB or more
- Disk Space: 2GB free
- Internet: High-speed connection

6. INSTALLATION

To install the software:
1. Download installer from company website
2. Run installer program
3. Follow on-screen instructions
4. Accept license agreement
5. Choose installation location
6. Wait for installation to complete
7. Restart computer if prompted
8. Launch application

7. BASIC OPERATIONS

Power On: Press power button for 2 seconds
Power Off: Hold power button for 5 seconds
Restart: Hold power + volume down for 10 seconds
Charging: Connect USB-C cable to power adapter

8. CONNECTIVITY

WiFi Setup:
1. Go to Settings
2. Select WiFi networks
3. Choose your network
4. Enter password
5. Click Connect

Bluetooth Setup:
1. Enable Bluetooth in Settings
2. Search for devices
3. Select device from list
4. Confirm pairing code

9. MAINTENANCE

Regular Maintenance:
- Clean screen with microfiber cloth
- Update software monthly
- Check storage space regularly
- Back up important data weekly

Cleaning:
- Use dry microfiber cloth
- Avoid liquid cleaners
- Don't use compressed air
- Clean vents with brush

10. TROUBLESHOOTING

Won't turn on: Charge for 30 minutes
Overheating: Close background apps, ensure ventilation
Slow performance: Clear cache, update software
Connectivity issues: Restart device, check network

11. WARRANTY

Warranty Coverage: 2 years from purchase
- Manufacturing defects
- Hardware failures
- Not covers: accidental damage, physical damage

To claim warranty:
1. Contact support with purchase receipt
2. Describe the issue
3. Follow support instructions
4. Device may be replaced or repaired

12. SUPPORT & UPDATES

Regular software updates available:
- Security patches monthly
- Feature updates quarterly
- Download from settings or website

For support, visit: support.company.com
Or email: product-support@company.com

13. SAFETY PRECAUTIONS

- Keep away from moisture
- Use appropriate power adapter
- Don't block ventilation
- Avoid extreme temperatures
- Don't disassemble device
- Use certified cables only

14. COMPLIANCE

This product complies with:
- FCC regulations
- CE marking
- RoHS directive
- GDPR data protection

For product inquiries, contact product@company.com
"""
    },
    "api_documentation.pdf": {
        "title": "API Documentation",
        "content": """
API DOCUMENTATION

Last Updated: March 2024

1. GETTING STARTED

Base URL: https://api.company.com/v1
Authentication: Bearer Token (JWT)
Format: JSON
Rate Limit: 1000 requests/hour

2. AUTHENTICATION

To authenticate:
1. Obtain API key from dashboard
2. Include in request header: Authorization: Bearer YOUR_API_KEY
3. API key expires after 30 days of inactivity
4. Rotate keys regularly for security

Generate new key:
- Login to dashboard
- Go to API Settings
- Click "Generate New Key"
- Copy key (shown only once)

3. ENDPOINTS

GET /users/{userId}
Returns: User profile information
Parameters: userId (required)
Example: GET /users/12345
Response: 200 OK

POST /orders
Creates new order
Parameters: items (required), shipping_address (required)
Example: POST /orders
Response: 201 Created

GET /products
Retrieves product catalog
Parameters: category (optional), limit (optional, default 20)
Example: GET /products?category=electronics&limit=50
Response: 200 OK

PUT /orders/{orderId}
Updates order information
Parameters: orderId (required), updates (required)
Example: PUT /orders/67890
Response: 200 OK

DELETE /orders/{orderId}
Cancels order
Parameters: orderId (required)
Example: DELETE /orders/67890
Response: 204 No Content

GET /orders/{orderId}
Retrieves order details
Parameters: orderId (required)
Response: 200 OK

POST /tickets
Creates support ticket
Parameters: title (required), description (required), priority (optional)
Response: 201 Created

4. ERROR CODES

200 OK: Successful request
201 Created: Resource created
204 No Content: Successful deletion
400 Bad Request: Invalid parameters
401 Unauthorized: Invalid authentication
403 Forbidden: Insufficient permissions
404 Not Found: Resource not found
429 Too Many Requests: Rate limit exceeded
500 Internal Server Error: Server error

5. REQUEST/RESPONSE FORMAT

Request Example:
POST /orders
Authorization: Bearer token123
Content-Type: application/json

{
  "items": [
    {"product_id": 1, "quantity": 2},
    {"product_id": 5, "quantity": 1}
  ],
  "shipping_address": {
    "street": "123 Main St",
    "city": "New York",
    "state": "NY",
    "zip": "10001"
  }
}

Response Example (200 OK):
{
  "success": true,
  "data": {
    "order_id": "ORD-2024-001",
    "total": 199.99,
    "status": "pending",
    "created_at": "2024-03-15T10:30:00Z"
  }
}

6. PAGINATION

For list endpoints:
- limit: Number of results (default 20, max 100)
- offset: Starting position (default 0)
- sort: Sort field (default: created_at)
- order: asc or desc (default: desc)

Example: GET /products?limit=50&offset=100&sort=price&order=asc

7. RATE LIMITING

- 1000 requests per hour
- 100 concurrent connections
- Headers included in response:
  - X-RateLimit-Limit: 1000
  - X-RateLimit-Remaining: 999
  - X-RateLimit-Reset: 1710519600

8. WEBHOOKS

Subscribe to events:
POST /webhooks
{
  "url": "https://yourserver.com/webhook",
  "events": ["order.created", "order.shipped"]
}

Events available:
- order.created
- order.shipped
- order.delivered
- order.cancelled
- user.registered
- payment.completed
- payment.failed

9. SANDBOX ENVIRONMENT

Test API: https://sandbox-api.company.com/v1
Test API Key: Available from dashboard
All operations are simulated
Data resets daily

10. BEST PRACTICES

- Always use HTTPS
- Validate responses
- Implement retry logic
- Cache when appropriate
- Monitor rate limits
- Log all requests
- Rotate API keys regularly
- Use API monitoring tools

11. SDK AVAILABILITY

Official SDKs available for:
- Python (pip install company-api)
- JavaScript/Node.js (npm install company-api)
- Java (Maven)
- Go (go get company-api)

12. SUPPORT

For API issues:
- Check documentation: docs.company.com
- Submit issue: github.com/company/api
- Email: api-support@company.com
- Status page: status.company.com

For developers, visit: developers.company.com
"""
    }
}

def create_pdf_document(filename, title, content):
    """Create a PDF document with given filename, title, and content."""
    doc = SimpleDocTemplate(
        os.path.join("company_docs", filename),
        pagesize=letter,
        rightMargin=72,
        leftMargin=72,
        topMargin=72,
        bottomMargin=18,
    )
    
    # Create styles
    styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=24,
        textColor='#1f4788',
        spaceAfter=30,
        alignment=1,  # Center alignment
    )
    
    body_style = ParagraphStyle(
        'CustomBody',
        parent=styles['BodyText'],
        fontSize=11,
        spaceAfter=12,
        alignment=4,  # Justify
    )
    
    # Build document content
    doc_content = []
    doc_content.append(Paragraph(title, title_style))
    doc_content.append(Spacer(1, 0.2*inch))
    
    # Split content into paragraphs and add to document
    paragraphs = content.strip().split('\n\n')
    for para in paragraphs:
        if para.strip():
            # Replace multiple newlines with spaces within paragraph
            para_text = ' '.join(para.strip().split('\n'))
            doc_content.append(Paragraph(para_text, body_style))
            doc_content.append(Spacer(1, 0.1*inch))
    
    # Build PDF
    doc.build(doc_content)
    print(f"✓ Created {filename}")

# Generate all PDFs
for filename, data in documents.items():
    create_pdf_document(filename, data['title'], data['content'])

print(f"\n✓ All {len(documents)} PDF documents created successfully in company_docs/")
