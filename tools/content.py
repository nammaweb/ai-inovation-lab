# -*- coding: utf-8 -*-
"""Editable content for the Namma Web website. Run `python3 tools/build.py` after changes."""
SITE = "https://www.nammaweb.com"
EMAIL_INFO = "info@nammaweb.com"
EMAIL_FOUNDER = "mallikarjunsnandyal@nammaweb.com"
EMAIL_HR = "hr.recruitment.nammaweb@outlook.in"
PHONE = "+91 92415 27429"
PHONE_TEL = "+919241527429"
HIRING_URL = "https://nammawebhiring.vercel.app/"
ELEVATE_URL = "https://eitbt.karnataka.gov.in/startup/public/168/elevate-shakti-2026/en"

# Exact Google Form URLs as supplied (do not edit).
FORMS = [
 ("competitive-exams","AI for Competitive Examinations","Apply for Competitive Exam AI Initiative","https://docs.google.com/forms/d/e/1FAIpQLSeHbuDkOgcz_18gnoib1f-aM8MF3a31sP533suSNeX4xTnb-A/viewform?usp=dialog"),
 ("neet-cet-jee","AI for NEET, CET and JEE","Apply for NEET / CET / JEE AI Initiative","https://docs.google.com/forms/d/e/1FAIpQLSdWqoW8Soq6AWH23w7tUYemjWy8_O5JnLizfnfTvMpXDdP3eA/viewform?usp=dialog"),
 ("k12-foundations","AI for K-12 Foundations","Apply for K-12 AI Initiative","https://docs.google.com/forms/d/e/1FAIpQLSfM0WNvOIfOyDGRlVwAco9vXmNmN-iezU5-C9l9ivIpp93ZSA/viewform?usp=dialog"),
 ("marketing-fellowship","Growth Marketing / AI Marketing Fellowship","Apply for Marketing Fellowship","https://docs.google.com/forms/d/e/1FAIpQLSe3VUtSbj0ne0PqszqARcYimmFIwaWq9-PCFA9g5GFmr9TkQg/viewform?usp=dialog"),
 ("class-11-12","Class 11–12 AI Initiatives","Apply for Class 11–12 AI Initiative","https://docs.google.com/forms/d/e/1FAIpQLSfZmnvWvxYgfiiEP1lOIbn7F-1MpdLjSpsvnh6YIEU-GiGCCw/viewform?usp=dialog"),
 ("internship-15-day","15-Day AI Internship Fellowship and Workshops","Apply for 15-Day AI Fellowship","https://docs.google.com/forms/d/e/1FAIpQLSdfaOw9we2kb9ZCTjhF24qkPyfyIYo8T5H2qpKes5Okr-n9tw/viewform?usp=dialog"),
 ("fintech-ai","FinTech AI Fellowship","Apply for FinTech AI Fellowship","https://docs.google.com/forms/d/e/1FAIpQLSeDElA6fXy79RZ0qYesXTVa4KJ9RAUmZyPWkSWy0RLeogO0AQ/viewform?usp=dialog"),
 ("generative-ai","Generative AI Fellowship","Apply for Generative AI Fellowship","https://docs.google.com/forms/d/e/1FAIpQLSc0ahZyeGxghay44xTS7mtefPVTU1bSPcv9N6bjeTQeNyyofQ/viewform?usp=dialog"),
]
FORM = {f[0]: f for f in FORMS}

PROG_DESC = {
 "competitive-exams": "AI-assisted preparation workshops for aspirants of KAS, Village Accountant (VA) and other competitive examinations: revision workflows, current-affairs synthesis and mock practice.",
 "neet-cet-jee": "AI-supported exam-preparation initiative for KCET, NEET and JEE aspirants: mock analysis, rapid-recall workflows and STEM problem-solving with AI.",
 "k12-foundations": "AI learning for school students in Grades 1–10, including summer-camp style sessions: computational logic, safe AI exploration and hands-on projects.",
 "marketing-fellowship": "Job-oriented fellowship on AI-assisted growth marketing: SEO, GEO/AEO, AI content and ad automation, and funnel analytics with live campaigns.",
 "class-11-12": "AI initiative for 1st and 2nd PUC students: Python foundations, AI-assisted concept mastery and rapid app prototyping alongside board-exam preparation.",
 "internship-15-day": "A short-format AI Internship Fellowship and workshop series with hands-on exposure to applied AI work. Internship queries: recruitment team.",
 "fintech-ai": "Fellowship on AI in finance, HR and GST auditing: intelligent finance automation and compliance analytics.",
 "generative-ai": "Job-oriented fellowship on generative AI: LLM fine-tuning, small language models, AI application building and deployment.",
}
PROG_EMAIL = {"internship-15-day": "hr.recruitment.nammaweb@outlook.in"}  # default: info@nammaweb.com

# YouTube IDs extracted from the supplied links
ELEVATE_VIDEOS = ["3bzY1vVEGKA","ySscCJVUvTM","QyGgVF54jKE","mzB0jnI6PGw","srtO0NCvys4"]
TESTIMONIAL_VIDEOS = ["0CSuyFaUUhM","z-sVClbhOQE","uawzwgw7L1Q","94dgNPENUgI","R-WOuaSl2d0","cNlep-DEeuk","CEcEG2gWXUc","gRrLVGHGK_o","b-INdcbhNpA","TaZHfSzWKU0","0ip68cAI96o"]
SHORTS = {"0ip68cAI96o": False}  # this one is a regular youtu.be video (16:9)

BRANCHES = [
 ("Nagasandra & Peenya (Bengaluru)", "Nagasandra hub: 111, 1st Main Rd, Nagara Bavi, Nalagadderanahalli, Peenya / Nagasandra, Bengaluru – 560073. Peenya Dasarahalli hub: Peenya Dasarahalli, Bengaluru – 560057.", "https://share.google/dAQlOaeaHHNArZ0lB", None),
 ("Nelamangala — Flagship Lab", "No. 27, Jayant Arcade, Next to Harsha International Public School, MS Ramaiah Harsha Hospital Road, Nanjappa Layout, Vijayanagara, Nelamangala – 562123.", "https://share.google/mhLqJhHSGNXaAkXTV", "+91 92415 27429"),
 ("Kengeri (Bengaluru)", "South-West Bengaluru, Kengeri, Karnataka — AI education and student fellowship hub along the Mysuru Road belt. Use the map link for directions.", "https://share.google/fJpT9ABJjH7i2o3IU", None),
]

SOLUTIONS = {
 "government": dict(name="Government AI Solutions", cta="Request Government AI Proposal", img="college-session-projector",
  desc="Sovereign, privately deployable and multilingual AI approaches for government departments and public-sector institutions.",
  problem="Public institutions handle sensitive citizen and departmental data. Sending that data to external public-cloud AI services raises questions of data residency, control and auditability.",
  approach="Namma Web works with departments to scope AI use cases, then designs deployments where data stays under institutional control — on-premises, in a private environment, or on edge devices.",
  caps=["Private and on-premises AI deployment design","Offline and edge inference for low-connectivity locations","Multilingual AI interfaces for Indian-language users","Knowledge assistants over institutional documents","Training and capacity building for departmental teams"],
  deploy=["On-premises servers inside departmental networks","Private cloud environments chosen by the institution","Edge devices at district, taluk or facility level"],
  uses=["Document search and summarisation for departmental records","Citizen-service assistants (subject to departmental approval)","AI skilling and awareness programmes for staff and students"],
  faq=[("Does Namma Web hold government empanelment?","No empanelment is claimed on this website. Contact us to discuss procurement routes."),("Can AI run without internet?","Offline inference is technically feasible on suitable hardware. Suitability depends on the model, task and hardware, which we assess during scoping.")]),
 "csr": dict(name="CSR Partnerships", cta="Discuss CSR Partnership", img="college-group-photo",
  desc="Measurable, well-governed social-impact partnerships in AI education, community health awareness and rural access.",
  problem="CSR teams need programmes that are implementable on the ground, measurable, and reported transparently.",
  approach="We co-design focused initiatives with clear objectives, defined beneficiaries, privacy safeguards and an agreed reporting format before work begins.",
  caps=["AI literacy and learning initiatives for schools and colleges","Community health awareness initiatives such as Elevate Shakthi","Implementation planning with local institutions","Impact tracking and periodic reporting"],
  deploy=["School and college campuses","Community and rural outreach settings","Partner-run centres"],
  uses=["Anaemia awareness and school-continuity support (see Elevate Shakthi)","AI labs and workshops for students","Skilling initiatives for young people"],
  faq=[("Which outcomes can be reported?","Only verified, dated outcomes with supporting evidence are reported. Targets are agreed with the partner up front."),("How is beneficiary privacy handled?","Programmes are designed to minimise personal data collection and protect the dignity of children and families.")]),
 "enterprise": dict(name="Enterprise AI Solutions", cta="Book Technical Consultation", img="team-research-lab",
  desc="Private AI, knowledge assistants, workflow automation and custom AI development with local inference options.",
  problem="Enterprises want AI productivity without exposing confidential documents, code or customer data to third-party services.",
  approach="We assess data sensitivity, latency and cost, then recommend the right mix of private, local or hybrid AI.",
  caps=["AI marketing, web and mobile app development, AI SaaS, SAP-related AI and custom HRMS/CRM work","Private knowledge assistants over internal documents","Workflow automation with AI components","Custom AI application development","Local and edge inference using optimised small models","Integration with existing enterprise systems"],
  deploy=["On-premises","Private cloud / VPC","Hybrid with strict data-boundary rules"],
  uses=["Internal helpdesk and policy assistants","Document classification and extraction","Meeting and report summarisation"],
  faq=[("Do you build custom models?","Scope is defined per engagement. Many use cases are served by adapting existing open models rather than training from scratch."),("Is there a standard price?","No pricing is published. Contact us for a scoped proposal.")]),
 "healthcare": dict(name="Healthcare AI", cta="Discuss Healthcare Collaboration", img="industry-event-audience",
  desc="Responsible AI for healthcare accessibility, awareness and screening support — with appropriate clinical governance.",
  problem="Many communities have limited access to early awareness and screening support. AI must be introduced carefully, with clinical oversight.",
  approach="We focus on awareness, screening support and referral pathways, working alongside qualified healthcare professionals and institutions.",
  caps=["Community health awareness tooling","Screening-support workflows that route to professionals","Multilingual patient-education content","Data minimisation and consent-aware design"],
  deploy=["Community camps and school outreach","Partner clinics and institutions"],
  uses=["Awareness and referral support","Health-education assistants"],
  faq=[("Is this medical diagnosis?","No. Namma Web's health initiatives are awareness and screening support. They do not replace diagnosis or treatment by a qualified clinician.")]),
 "education": dict(name="Education AI Solutions", cta="Discuss an Institutional AI Lab", img="computer-lab-session",
  desc="Institutional AI labs, offline AI assistance and AI learning initiatives for schools, colleges and universities.",
  problem="Institutions need AI exposure for students and faculty, often with limited bandwidth and strong privacy expectations.",
  approach="We set up institutional AI labs and workshops, and explore offline-capable AI assistance for classrooms.",
  caps=["School and college AI workshops, teacher-training (FDP) sessions and College Centre of Excellence support","Institutional AI Lab setup and workshops","AI Research Fellowships and Internship Fellowships","Offline AI assistance for campuses (see Saraswathi AI)","Faculty orientation sessions"],
  deploy=["School and college campuses","Computer labs with local inference"],
  uses=["Student AI workshops","Faculty AI orientation","Project-based AI learning"],
  faq=[("Do you run sessions at colleges?","Yes — the photographs on this site show Namma Web sessions at college and skill-training venues."),("Where do students apply?","See the Fellowships page for application links."),("How do college placement cells start?","See the College CoE page, or take the aptitude / placement test.")]),
 "financial-technology": dict(name="Financial Technology AI", cta="Discuss FinTech AI Collaboration", img="college-session-talk",
  desc="Responsible AI for analytics, financial intelligence and fraud-risk support — without claims of regulatory approval.",
  problem="Financial workflows benefit from AI analytics, but data sensitivity and regulatory expectations demand cautious design.",
  approach="We prototype analytics and risk-support tools within the client's data boundary and compliance framework.",
  caps=["Financial document analysis","Analytics dashboards and AI-assisted insights","Fraud-risk signal support (decision support, not automated decisions)","Private deployment options"],
  deploy=["Client-controlled private environments"],
  uses=["Report summarisation","Anomaly flagging for human review"],
  faq=[("Is Namma Web RBI or SEBI approved?","No regulatory approval is claimed. Regulated use is the responsibility of the deploying institution; we support compliant design.")]),
}

ARTICLES = [
 dict(slug="what-is-sovereign-ai", title="What Is Sovereign AI? A Practical Explanation for Indian Organisations", cat="Sovereign AI", date="2026-11-28",
  desc="A plain-language explanation of sovereign AI: data control, local processing and private deployment.",
  body=["Sovereign AI refers to AI capability that an organisation or country can operate under its own control — its own data, infrastructure and governance — rather than depending entirely on external services.","For Indian institutions this typically involves four questions: where data is stored, where inference runs, who can audit the system, and whether Indian languages are well supported.","Sovereignty is a spectrum, not a label. A system running on a private server in India is more controlled than a public API, but real sovereignty also depends on access controls, logging, update practices and the provenance of the models used.","Namma Web works on privacy-first, locally deployable AI. Specific deployments are scoped case by case."]),
 dict(slug="4-bit-quantisation-explained", title="4-bit Quantisation Explained: Memory Savings and Trade-offs", cat="4-bit Quantisation", date="2026-11-28",
  desc="How 4-bit quantisation reduces model memory, and why accuracy and speed still need testing.",
  body=["Quantisation stores model weights using fewer bits. A 7-billion-parameter model needs roughly 14 GB for weights at 16-bit precision, and roughly 3.5 GB at 4-bit, before overheads such as quantisation scales and the KV cache.","Common approaches include GPTQ and AWQ (post-training methods) and GGUF (a file format used by llama.cpp that supports several 4-bit schemes).","Lower precision can reduce accuracy, and speed gains depend on hardware and software kernels. Always evaluate on your own tasks and devices.","Read the technical page on 4-bit Small Language Models for more detail."]),
 dict(slug="offline-ai-for-schools-and-institutions", title="Offline AI for Schools and Institutions: What Is Realistic?", cat="Offline AI", date="2026-11-28",
  desc="What offline AI can and cannot do on local hardware in classrooms and institutions.",
  body=["Offline AI runs the model on local hardware, so prompts and documents need not leave the building. This helps where bandwidth is limited or data is sensitive.","Smaller, optimised models can handle summarisation, question answering over local documents and drafting. They are generally less capable than the largest cloud models.","Hardware sizing matters: memory, storage and processor or GPU capability decide which models are practical.","A short pilot on real tasks is the best way to judge fit."]),
]
