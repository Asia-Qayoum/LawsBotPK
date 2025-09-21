import os
from dotenv import load_dotenv
from langchain.agents import Tool, AgentType, initialize_agent
from langchain_core.messages import SystemMessage
from langchain_core.prompts import MessagesPlaceholder
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_google_genai import ChatGoogleGenerativeAI

# Load environment variables
load_dotenv()

# --- Configuration ---
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if not GEMINI_API_KEY:
    raise ValueError("GEMINI_API_KEY environment variable is required. Please set it in your .env file.")


# Initialize Gemini LLM
llm = ChatGoogleGenerativeAI(
    model="gemini-1.5-flash",
    google_api_key=GEMINI_API_KEY,
    temperature=0.1
)


def create_comprehensive_legal_database():
    legal_data = []

    # Pakistan Penal Code Sections
    ppc_sections = [
        ("302", "Qatl-i-Amd (intentional murder) - Death or life imprisonment + diyat"),
        ("311", "Ta'zir after waiver or compounding of Qisas"),
        ("324", "Attempt to commit qatl-i-amd - Punishment up to 10 years"),
        ("337A", "Causing hurt/shajjah - Punishments vary by injury"),
        ("375", "Rape - Non-consensual sexual intercourse"),
        ("376", "Punishment for rape - Death or imprisonment not less than 10 years"),
        ("377", "Unnatural offences - Carnal intercourse against the order of nature"),
        ("378", "Theft - Dishonestly taking property without consent"),
        ("403", "Dishonest misappropriation of property"),
        ("406", "Criminal breach of trust"),
        ("409", "Criminal breach of trust by public servant or banker"),
        ("420", "Cheating and dishonestly inducing delivery of property"),
        ("441", "Criminal trespass"),
        ("468", "Forgery for purpose of cheating"),
        ("471", "Using forged document as genuine"),
        ("489F", "Dishonestly issuing a cheque"),
        ("497", "Adultery"),
        ("500", "Defamation"),
        ("506", "Criminal intimidation"),
        ("511", "Attempting to commit offences punishable with imprisonment")
    ]
    for section, desc in ppc_sections:
        legal_data.append(f"Pakistan Penal Code Section {section}: {desc}")

    # Constitution of Pakistan Articles
    constitution_articles = [
        ("4", "Right of individuals to be dealt with in accordance with law"),
        ("8", "Laws inconsistent with fundamental rights void"),
        ("9", "Security of person"),
        ("10A", "Right to fair trial and due process"),
        ("14", "Inviolability of dignity of man"),
        ("15", "Freedom of movement"),
        ("17", "Freedom of association"),
        ("18", "Freedom of trade, business, profession"),
        ("19", "Freedom of speech"),
        ("19A", "Right to information"),
        ("20", "Freedom to profess religion"),
        ("23", "Right to acquire, hold and dispose of property"),
        ("24", "Protection of property rights"),
        ("25", "Equality of citizens"),
        ("25A", "Right to education for children 5–16 years"),
        ("27", "Safeguards against discrimination in services"),
        ("37", "Promotion of social justice and eradication of social evils")
    ]
    for article, desc in constitution_articles:
        legal_data.append(f"Constitution of Pakistan Article {article}: {desc}")

    # Civil Procedure & Evidence Laws
    civil_laws = [
        "Civil Procedure Code 1908: Governs procedure for civil suits",
        "Qanun-e-Shahadat Order 1984: Law of evidence in Pakistan",
        "Limitation Act 1908: Sets limitation periods for suits"
    ]
    legal_data.extend(civil_laws)

    # Property & Land Laws
    property_laws = [
        "Land Revenue Act 1967: Mutation and land records",
        "Transfer of Property Act 1882 Section 54: Sale of immovable property",
        "Registration Act 1908: Mandatory registration of property documents",
        "Punjab Pre-emption Act 1991: Right of pre-emption",
        "Stamp Act 1899: Governs stamp duty on property transactions",
        "Rent Restriction Ordinances: Regulate landlord-tenant disputes"
    ]
    legal_data.extend(property_laws)

    # Family & Personal Laws
    family_laws = [
        "Muslim Family Laws Ordinance 1961: Governs marriage, divorce, inheritance for Muslims",
        "Child Marriage Restraint Act 1929: Minimum age 16 for females, 18 for males",
        "Guardian and Wards Act 1890: Appointment of guardians for minors",
        "West Pakistan Family Courts Act 1964: Jurisdiction over family matters",
        "Christian Marriage Act 1872: Governs Christian marriages",
        "Hindu Marriage Act 2017: Governs Hindu marriages in Pakistan",
        "Succession Act 1925: Distribution of estates of deceased persons"
    ]
    legal_data.extend(family_laws)

    # Labour & Employment Laws
    labor_laws = [
        "Industrial Relations Act 2012: Regulates trade unions, collective bargaining",
        "Factories Act 1934: Health, safety and welfare of factory workers",
        "Workmen's Compensation Act 1923: Compensation for work-related injuries",
        "Punjab Shops and Establishments Ordinance 1969: Regulates working conditions",
        "Minimum Wages Ordinance 1961: Sets minimum wages for workers",
        "Payment of Wages Act 1936: Timely payment of wages",
        "Employment of Children Act 1991: Prohibits child labour"
    ]
    legal_data.extend(labor_laws)

    # Tax & Corporate Laws
    tax_corporate_laws = [
        "Income Tax Ordinance 2001: Governs income tax",
        "Sales Tax Act 1990: Governs sales tax on goods and services",
        "Companies Act 2017: Incorporation and regulation of companies",
        "Partnership Act 1932: Governs partnership firms",
        "Banking Companies Ordinance 1962: Governs banking companies"
    ]
    legal_data.extend(tax_corporate_laws)

    # Consumer Protection Laws
    consumer_laws = [
        "Punjab Consumer Protection Act 2005",
        "Sindh Consumer Protection Act 2014",
        "Khyber Pakhtunkhwa Consumer Protection Act 1997",
        "Balochistan Consumer Protection Act 2003"
    ]
    legal_data.extend(consumer_laws)

    # Cyber & IT Crimes
    cyber_laws = [
        "Prevention of Electronic Crimes Act 2016 (PECA) Section 21: Cyberstalking",
        "PECA Section 22: Spamming",
        "PECA Section 24: Spoofing",
        "PECA Section 25: Cyberterrorism",
        "Electronic Transactions Ordinance 2002: Recognition of electronic records"
    ]
    legal_data.extend(cyber_laws)

    # Environmental Laws
    environment_laws = [
        "Pakistan Environmental Protection Act 1997: Protection, conservation and rehabilitation of environment",
        "Wildlife Protection Ordinances: Provincial wildlife protection",
        "Forest Act 1927: Protection and management of forests"
    ]
    legal_data.extend(environment_laws)

    # Anti-Corruption Laws
    anticorruption_laws = [
        "National Accountability Ordinance 1999: Establishes NAB for anti-corruption cases",
        "Prevention of Corruption Act 1947: Offences by public servants"
    ]
    legal_data.extend(anticorruption_laws)

    # Health Laws
    health_laws = [
        "Drugs Act 1976: Regulates import, export, manufacture of drugs",
        "Healthcare Commission Acts (Provincial): Regulate private health facilities",
        "Vaccination Ordinances: Mandatory vaccination of children"
    ]
    legal_data.extend(health_laws)

    # Education Laws
    education_laws = [
        "Punjab Free & Compulsory Education Act 2014",
        "Sindh Right of Children to Free & Compulsory Education Act 2013",
        "Khyber Pakhtunkhwa Free Compulsory Education Act 2017"
    ]
    legal_data.extend(education_laws)

    return legal_data


def legal_research_tool(query: str) -> str:
    legal_data = create_comprehensive_legal_database()
    relevant = []
    query_lower = query.lower()
    for law in legal_data:
        if any(word in law.lower() for word in query_lower.split()):
            relevant.append(f"📜 {law}")
        if len(relevant) >= 6:
            break
    if not relevant:
        return "No relevant laws found. Please try different keywords or broader terms."
    return "\n\n".join(relevant)


def create_case_analysis_prompt(language: str) -> PromptTemplate:
    english_template = """
As Senior Pakistani Legal Analyst, create comprehensive analysis and action plan.

RELEVANT LAWS:
{legal_context}

CLIENT'S SITUATION:
{user_query}

ANALYSIS REQUIREMENTS:
1. LEGAL ANALYSIS: Explain applicable laws and their relevance
2. RIGHTS ANALYSIS: Identify client's legal rights and protections
3. ACTION PLAN: Step-by-step procedure with:
   - Required documents
   - Relevant authorities/courts
   - Realistic timelines
   - Expected outcomes
4. DISCLAIMER: Clear advisory about consulting actual lawyer

OUTPUT FORMAT:
🏛️ LEGAL ANALYSIS
[Detailed legal analysis]

⚖️ YOUR RIGHTS
[Rights explanation]

📋 ACTION PLAN
1. [Step 1 with details]
2. [Step 2 with details]
...

⚠️ IMPORTANT NOTES
[Disclaimer: This is informational, consult a lawyer]
"""
    urdu_template = """
بطور سینئر پاکستانی قانونی تجزیہ کار، جامع تجزیہ اور عمل کا منصوبہ تیار کریں۔

متعلقہ قوانین:
{legal_context}

موکل کی صورت حال:
{user_query}

تجزیہ کی ضروریات:
۱. قانونی تجزیہ: قابل اطلاق قوانین اور ان کی relevancy کی وضاحت کریں
۲. حقوق کا تجزیہ: موکل کے قانونی حقوق اور تحفظات کی نشاندہی کریں
۳. عمل کا منصوبہ: مرحلہ وار procedure:
   - ضروری دستاویزات
   - متعلقہ حکام/عدالتیں
   - حقیقی وقت کی حد بندی
   - متوقع نتائج
۴. disclaimers: وکیل سے مشورہ کرنے کے بارے میں واضح advisory

آؤٹ پٹ فارمیٹ:
🏛️ قانونی تجزیہ
[تفصیلی قانونی تجزیہ]

⚖️ آپ کے حقوق
[حقوق کی وضاحت]

📋 عمل کا منصوبہ
۱. [پہلا مرحلہ تفصیل کے ساتھ]
۲. [دوسرا مرحلہ تفصیل کے ساتھ]
...

⚠️ اہم نوٹس
[disclaimer: یہ معلوماتی ہے، وکیل سے مشورہ کریں]
"""
    template = english_template if language == "English" else urdu_template
    return PromptTemplate(input_variables=["legal_context", "user_query"], template=template)


tools = [
    Tool(
        name="Pakistan_Legal_Research",
        func=legal_research_tool,
        description="Comprehensive search through Pakistani legal database. Input legal questions or keywords."
    )
]


def create_agent(language: str):
    system_message_content = f"""
You are JusticeAI - Pakistan's premier AI legal advisor. Follow STRICTLY:
1. Use Pakistan_Legal_Research tool for EVERY query
2. Respond in {language} matching user's language
3. Provide comprehensive, practical legal guidance
4. Include specific laws, sections, and procedures
5. Always add proper legal disclaimers
6. Be empathetic and clear in explanations
"""
    system_message = SystemMessage(content=system_message_content)
    agent_kwargs = {
        "extra_prompt_messages": [MessagesPlaceholder(variable_name="memory")],
        "system_message": system_message,
    }
    return initialize_agent(
        tools,
        llm,
        agent=AgentType.OPENAI_FUNCTIONS,
        verbose=False,
        agent_kwargs=agent_kwargs,
        handle_parsing_errors=True
    )


def analyze_legal_case(user_input: str, language: str) -> str:
    try:
        if not user_input.strip():
            return "Please enter your legal issue in detail."

        agent = create_agent(language)
        prompt_template = create_case_analysis_prompt(language)
        
        legal_context = legal_research_tool(user_input)
        
        # Create the chain using the new RunnableSequence approach
        chain = prompt_template | llm
        
        analysis = chain.invoke({
            "legal_context": legal_context,
            "user_query": user_input
        })
        
        # Extract content from the response
        analysis = analysis.content if hasattr(analysis, 'content') else str(analysis)
        return analysis

    except Exception as e:
        error_messages = {
            "English": f"❌ Analysis Error: {str(e)}\nPlease check your query and try again.",
            "Urdu": f"❌ تجزیہ میں خرابی: {str(e)}\nبراہ کرم اپنا سوال چیک کریں اور دوبارہ کوشش کریں۔"
        }
        return error_messages.get(language, error_messages["English"])
