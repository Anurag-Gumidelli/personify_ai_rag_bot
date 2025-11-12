# Work Experience

## Ciena | Software Engineer II
**Duration**: July 2023 - Present | Burlington, MA

### Company Context
Ciena is a global leader in networking systems, services, and software. The company specializes in high-performance networking solutions for telecommunications service providers, cable operators, governments, and enterprises worldwide.

### Role & Responsibilities
As a Software Engineer II, I work on high-performance networking systems that handle millions of packets per second. My role involves optimizing system performance, leading migration efforts to modern configuration standards, and implementing new features for multi-threaded packet processing systems. I collaborate with cross-functional teams and lead small engineering teams to deliver critical infrastructure improvements.

### Key Achievements

**1. System Performance Optimization - Message Size Reduction**
- **Achievement**: Optimized system performance by decoupling configuration and statistics messaging into separate queues
- **Technologies used**: C/C++, Network Programming, Socket Programming
- **Challenge**: The system was sending large messages (48k bytes) that included both configuration and statistics data, causing scalability issues with socket connections
- **Solution**: Architected and implemented a solution to separate configuration and statistics into distinct message queues, allowing for more efficient data transmission
- **Result**: Reduced message size by 98% (from 48k to 2k bytes) and significantly improved scalability of socket connections

**2. YANG-Based Configuration Migration**
- **Achievement**: Led migration efforts from proprietary CLI to YANG-based HQoS configuration models
- **Technologies used**: YANG, NETCONF, Network Configuration Protocols
- **Challenge**: Legacy proprietary CLI limited interoperability and standardization
- **Solution**: Designed and implemented YANG-based HQoS configuration models and Virtual Forwarding Plane health monitoring models
- **Result**: Enabled NETCONF-based standardized configuration, improving system interoperability and maintainability

**3. Per-Interface Statistics Implementation**
- **Achievement**: Led a 3-person team to implement per-interface statistics for multi-threaded packet processing
- **Technologies used**: C/C++, Multi-threading, Network Protocols
- **Challenge**: Needed visibility into packet processing across multiple threads and protocols for millions of packets per second
- **Solution**: Designed and implemented packet demarcation, worker identification, and protocol-level reporting system. Collaborated with cross-functional teams to support multiple protocols
- **Result**: Improved traffic visibility for millions of packets per second, enabling better debugging and monitoring capabilities

**4. Performance Optimization Through Profiling**
- **Achievement**: Improved traffic throughput by 5% through systematic code optimization
- **Technologies used**: Profiling Tools, C/C++, Performance Testing
- **Challenge**: System performance needed improvement to handle increasing traffic loads
- **Solution**: Profiled code to identify bottlenecks, removed dead code and unnecessary dependencies, optimized critical paths
- **Result**: 5% improvement in traffic throughput, validated through capacity testing and traffic profiling

### Technical Stack
- **Languages**: C/C++, YANG
- **Protocols**: NETCONF, Network Protocols
- **Tools**: Profiling tools, GDB debugger, Wireshark
- **Concepts**: Multi-threading, Socket Programming, Network Configuration, Performance Optimization

### Team & Collaboration
- Led a 3-person team for per-interface statistics implementation
- Collaborated with cross-functional teams across multiple protocols
- Worked closely with QA teams for capacity testing and validation

---

## Amazon - AWS | Software Engineer Intern
**Duration**: September 2022 - December 2022 | Bellevue, WA

### Company Context
Amazon Web Services (AWS) is the world's leading cloud computing platform, providing on-demand cloud computing services to millions of customers worldwide.

### Role & Responsibilities
Worked on the Amazon SNS (Simple Notification Service) team to extend the capabilities of the messaging service. Designed and implemented client libraries in multiple programming languages to overcome payload limitations and enable enterprise-scale messaging.

### Key Achievements

**1. Amazon SNS Extended Client Libraries**
- **Achievement**: Designed and implemented Amazon SNS Extended Client libraries in Python and JavaScript
- **Technologies used**: Python, JavaScript, AWS SDK, Amazon S3, Amazon SNS
- **Challenge**: Amazon SNS had a 256KB payload limit that prevented customers from sending large messages
- **Solution**: Designed and implemented client libraries that automatically offload large messages to Amazon S3, with seamless integration into existing SNS workflows
- **Result**: Enabled reliable enterprise-scale messaging beyond the 256KB limit
- **Impact**: 1.5M+ all-time downloads, 60K+ monthly downloads
- **Link**: https://pypistats.org/packages/amazon-sns-extended-client

**2. Multi-Language API Parity**
- **Achievement**: Ensured consistent developer experience across Python and JavaScript ecosystems
- **Technologies used**: Python, JavaScript, AWS SDK Design Patterns
- **Challenge**: Different language ecosystems often have inconsistent APIs, causing friction for multi-language teams
- **Solution**: Unified design patterns across both languages, ensuring API parity and consistent behavior
- **Result**: Reduced onboarding friction for multi-language teams and accelerated adoption

**3. Production-Grade Open Source Delivery**
- **Achievement**: Delivered production-ready, open-source libraries aligned with AWS best practices
- **Technologies used**: Test Automation, CI/CD, Documentation Tools
- **Solution**: Implemented comprehensive test automation, modular abstractions, and thorough documentation
- **Result**: Production-grade libraries adopted by the developer community with 1.5M+ downloads

### Technical Stack
- **Languages**: Python, JavaScript
- **AWS Services**: Amazon SNS, Amazon S3, AWS SDK
- **Tools**: Test automation frameworks, CI/CD pipelines
- **Practices**: Open-source development, API design, documentation

### Team & Collaboration
- Worked with AWS SDK team on design patterns
- Collaborated with SNS service team on integration
- Engaged with open-source community for feedback and improvements

---

## Juniper Networks | Software Engineer Intern
**Duration**: May 2022 - August 2022 | Westford, MA

### Company Context
Juniper Networks is a leading provider of networking products and services, specializing in high-performance networking solutions. The 128 Technology division focuses on SD-WAN (Software-Defined Wide Area Network) solutions.

### Role & Responsibilities
Worked with the 128 Technology Engineering department on the SD-WAN product, focusing on automated testing infrastructure and developer tools to improve product quality and reduce customer-facing issues.

### Key Achievements

**1. Automated Testing Platform**
- **Achievement**: Built an automated testing platform to catch issues at build time
- **Technologies used**: C++, Robot Framework, Test Automation
- **Challenge**: Issues were being discovered in production, leading to customer site events
- **Solution**: Designed and implemented automated testing platform that runs at build time to catch issues before deployment
- **Result**: Estimated 25% reduction in site events
- **Impact**: Improved product quality and reduced customer-facing issues

**2. Customer Support Slack Bot**
- **Achievement**: Developed a Slack Bot for Customer Support teams to investigate and resolve issues
- **Technologies used**: Python, Slack API, Data Collection Tools
- **Challenge**: Customer Support teams spent significant time manually collecting data from affected devices
- **Solution**: Built automated Slack Bot that streamlines data collection from affected devices
- **Result**: Reduced investigation time, saving approximately 350 engineering hours
- **Impact**: Faster resolution of customer issues and improved support efficiency

### Technical Stack
- **Languages**: C++, Python
- **Frameworks**: Robot Framework
- **Tools**: Slack API, Testing Tools
- **Concepts**: Test Automation, DevOps, Customer Support Tools

### Team & Collaboration
- Worked with 128 Technology Engineering department
- Collaborated with Customer Support teams to understand pain points
- Integrated with existing development and support workflows

---

## University of Massachusetts - Amherst | Teaching Assistant
**Duration**: August 2020 - May 2022 | Amherst, MA

### Role & Responsibilities
Teaching Assistant for the College of Information and Computer Science, supporting students in learning programming fundamentals and computer science concepts.

### Key Achievements

**1. Student Tutoring and Support**
- **Achievement**: Tutored for 100+ hours to support students in classes
- **Technologies taught**: Java, Python
- **Approach**: One-on-one tutoring, group sessions, office hours
- **Result**: Helped students understand programming concepts and improve their coding skills

**2. Teaching and Mentoring**
- **Achievement**: Taught 100+ students programming fundamentals
- **Focus**: Helping students navigate Java and Python programming languages
- **Impact**: Developed strong communication and mentoring skills while helping students succeed

### Skills Developed
- Technical communication and explanation
- Mentoring and teaching
- Patience and problem-solving
- Breaking down complex concepts for beginners

---

## Career Progression Summary

**Total Professional Experience**: ~2.5 years full-time + internships  
**Companies**: Ciena (current), Amazon AWS, Juniper Networks  
**Focus Areas**: Systems programming, network protocols, performance optimization, developer tools  
**Leadership**: Led 3-person team, mentored 100+ students  
**Impact**: 98% message size reduction, 5% throughput improvement, 1.5M+ library downloads, 350 hours saved
