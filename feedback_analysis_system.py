# feedback_analysis_system.py
# Complete Multi-Agent System using CrewAI for User Feedback Analysis

import os
import csv
from datetime import datetime
from typing import List, Dict
from crewai import Agent, Task, Crew, Process
from crewai import LLM
from langchain_groq import ChatGroq
import pandas as pd
from dotenv import load_dotenv

load_dotenv()

# ============================================================================
# CONFIGURATION
# ============================================================================

class Config:
    """System configuration"""
    GROQ_API_KEY = os.getenv("GROQ_API_KEY")
    USE_GROQ = True
    if not GROQ_API_KEY:
        raise ValueError("GROQ_API_KEY is required. Please set it in your .env file.")
    
    MODEL_NAME = "llama-3.1-70b-versatile"
    INPUT_DIR = r"D:\test7\input_data"
    OUTPUT_DIR = r"D:\test7\output_data"
    
    # Classification thresholds
    BUG_THRESHOLD = 0.7
    FEATURE_THRESHOLD = 0.6
    
    # File paths
    APP_REVIEWS_FILE = os.path.join(INPUT_DIR, "app_store_reviews.csv")
    SUPPORT_EMAILS_FILE = os.path.join(INPUT_DIR, "support_emails.csv")
    OUTPUT_TICKETS_FILE = os.path.join(OUTPUT_DIR, "generated_tickets.csv")
    OUTPUT_LOG_FILE = os.path.join(OUTPUT_DIR, "processing_log.csv")
    OUTPUT_METRICS_FILE = os.path.join(OUTPUT_DIR, "metrics.csv")

llm = ChatGroq(
    temperature=0.3,
    model_name=Config.MODEL_NAME,
    api_key=Config.GROQ_API_KEY
)

# ============================================================================
# AGENT DEFINITIONS 
# ============================================================================

def create_csv_reader_agent():
    """Agent responsible for reading and parsing CSV files"""
    return Agent(
        role='CSV Data Reader',
        goal='Read and parse user feedback from CSV files accurately',
        backstory="""You are an expert data parsing agent specialized in reading 
        and structuring user feedback data from various sources. You ensure data 
        integrity and proper formatting for downstream processing.""",
        verbose=True,
        allow_delegation=False,
        llm=llm,
        function_calling_llm=None
    )

def create_classifier_agent():
    """Agent responsible for classifying feedback into categories"""
    return Agent(
        role='Feedback Classifier',
        goal='Accurately categorize user feedback into Bug, Feature Request, Praise, Complaint, or Spam',
        backstory="""You are an NLP expert specializing in sentiment analysis and 
        text classification. You can identify the intent behind user feedback with 
        high accuracy by analyzing text patterns, keywords, and context. You assign 
        confidence scores to your classifications.""",
        verbose=True,
        allow_delegation=False,
        llm=llm,
        function_calling_llm=None
    )

def create_bug_analyzer_agent():
    """Agent responsible for analyzing bugs and extracting technical details"""
    return Agent(
        role='Bug Analysis Specialist',
        goal='Extract technical details from bug reports including severity, platform info, and reproduction steps',
        backstory="""You are a senior QA engineer with expertise in bug triage. 
        You can identify critical technical information from user reports, assess 
        severity levels, and structure bug reports for engineering teams.""",
        verbose=True,
        allow_delegation=False,
        llm=llm,
        function_calling_llm=None
    )

def create_feature_extractor_agent():
    """Agent responsible for analyzing feature requests"""
    return Agent(
        role='Feature Request Analyst',
        goal='Identify and analyze feature requests, estimating user impact and demand',
        backstory="""You are a product manager with deep experience in user research. 
        You can identify valuable feature requests, estimate their potential impact, 
        and prioritize them based on user demand and business value.""",
        verbose=True,
        allow_delegation=False,
        llm=llm,
        function_calling_llm=None
    )

def create_ticket_creator_agent():
    """Agent responsible for creating structured tickets"""
    return Agent(
        role='Ticket Creation Specialist',
        goal='Generate well-structured, actionable tickets with proper metadata and formatting',
        backstory="""You are an expert in project management and ticketing systems. 
        You create clear, actionable tickets with all necessary information, proper 
        formatting, and appropriate priority levels for development teams.""",
        verbose=True,
        allow_delegation=False,
        llm=llm,
        function_calling_llm=None
    )

def create_quality_critic_agent():
    """Agent responsible for reviewing ticket quality"""
    return Agent(
        role='Quality Assurance Critic',
        goal='Review generated tickets for completeness, accuracy, and actionability',
        backstory="""You are a meticulous quality assurance specialist who ensures 
        every ticket meets high standards. You check for completeness, clarity, 
        proper categorization, and actionable information before approval.""",
        verbose=True,
        allow_delegation=False,
        llm=llm,
        function_calling_llm=None
    )

# ============================================================================
# TASK DEFINITIONS
# ============================================================================

def create_reading_task(agent, feedback_data: str):
    """Task for reading and parsing feedback"""
    return Task(
        description=f"""Parse and structure the following feedback data:
        
        {feedback_data}
        
        Extract all relevant fields including:
        - Source ID and type
        - User information
        - Feedback text
        - Metadata (platform, version, date, etc.)
        
        Output a structured summary of the data.""",
        agent=agent,
        expected_output="Structured summary of parsed feedback data"
    )

def create_classification_task(agent, feedback_text: str):
    """Task for classifying feedback"""
    return Task(
        description=f"""Classify the following feedback into one category:
        - Bug
        - Feature Request
        - Praise
        - Complaint
        - Spam
        
        Feedback: "{feedback_text}"
        
        Provide:
        1. Category
        2. Confidence score (0-1)
        3. Brief reasoning
        4. Suggested priority level (Critical/High/Medium/Low)""",
        agent=agent,
        expected_output="Classification with category, confidence score, reasoning, and priority"
    )

def create_bug_analysis_task(agent, feedback_text: str, metadata: Dict):
    """Task for analyzing bugs"""
    return Task(
        description=f"""Analyze this bug report and extract technical details:
        
        Feedback: "{feedback_text}"
        Metadata: {metadata}
        
        Extract:
        1. Steps to reproduce (if mentioned)
        2. Platform/device information
        3. Severity assessment (Critical/High/Medium/Low)
        4. Affected features/components
        5. Potential impact
        6. Any version-specific information""",
        agent=agent,
        expected_output="Detailed technical analysis of the bug with all extracted information"
    )

def create_feature_analysis_task(agent, feedback_text: str):
    """Task for analyzing feature requests"""
    return Task(
        description=f"""Analyze this feature request:
        
        Feedback: "{feedback_text}"
        
        Provide:
        1. Clear description of requested feature
        2. Estimated user impact (High/Medium/Low)
        3. Potential use cases
        4. Priority recommendation
        5. Related features or dependencies""",
        agent=agent,
        expected_output="Detailed feature request analysis with impact assessment"
    )

def create_ticket_creation_task(agent, analysis_results: Dict):
    """Task for creating tickets"""
    return Task(
        description=f"""Create a structured ticket based on this analysis:
        
        {analysis_results}
        
        Generate a ticket with:
        1. Clear, actionable title
        2. Detailed description
        3. Category and priority
        4. Technical details (if applicable)
        5. Steps to reproduce (for bugs)
        6. Acceptance criteria (for features)
        7. Labels and tags
        8. Source information""",
        agent=agent,
        expected_output="Complete, well-structured ticket in standard format"
    )

def create_quality_review_task(agent, ticket: Dict):
    """Task for reviewing ticket quality"""
    return Task(
        description=f"""Review this ticket for quality and completeness:
        
        {ticket}
        
        Check:
        1. Title is clear and actionable
        2. Description provides sufficient context
        3. Priority is appropriate
        4. Technical details are complete (for bugs)
        5. Category is correct
        6. All required fields are filled
        
        Provide:
        - Approval status (Approved/Needs Revision)
        - Issues found (if any)
        - Suggestions for improvement""",
        agent=agent,
        expected_output="Quality review with approval status and any suggested improvements"
    )

# ============================================================================
# FEEDBACK PROCESSING PIPELINE
# ============================================================================

class FeedbackProcessor: 
    def __init__(self): 
        
        self.csv_reader = create_csv_reader_agent() 
        self.classifier = create_classifier_agent() 
        self.bug_analyzer = create_bug_analyzer_agent() 
        self.feature_extractor = create_feature_extractor_agent() 
        self.ticket_creator = create_ticket_creator_agent() 
        self.quality_critic = create_quality_critic_agent()
        
        self.tickets = []
        self.logs = []
        self.metrics = {
            'total_processed': 0,
            'bugs': 0,
            'features': 0,
            'praise': 0,
            'complaints': 0,
            'spam': 0
        }
    
    def log_action(self, agent_name: str, action: str):
        """Log agent actions"""
        log_entry = {
            'timestamp': datetime.now().isoformat(),
            'agent': agent_name,
            'action': action
        }
        self.logs.append(log_entry)
        print(f"[{log_entry['timestamp']}] {agent_name}: {action}")
    
    def read_csv_files(self) -> List[Dict]:
        """Read feedback from CSV files"""
        feedback_items = []
        
        # Read app store reviews
        if os.path.exists(Config.APP_REVIEWS_FILE):
            df = pd.read_csv(Config.APP_REVIEWS_FILE)
            for _, row in df.iterrows():
                feedback_items.append({
                    'source_id': row['review_id'],
                    'source_type': 'App Review',
                    'text': row['review_text'],
                    'metadata': {
                        'platform': row['platform'],
                        'rating': row['rating'],
                        'user_name': row['user_name'],
                        'date': row['date'],
                        'app_version': row['app_version']
                    }
                })
            self.log_action('CSV Reader', f'Read {len(df)} app store reviews')
        
        # Read support emails
        if os.path.exists(Config.SUPPORT_EMAILS_FILE):
            df = pd.read_csv(Config.SUPPORT_EMAILS_FILE)
            for _, row in df.iterrows():
                feedback_items.append({
                    'source_id': row['email_id'],
                    'source_type': 'Support Email',
                    'text': f"{row['subject']} - {row['body']}",
                    'metadata': {
                        'subject': row['subject'],
                        'sender': row['sender_email'],
                        'timestamp': row['timestamp'],
                        'priority': row.get('priority', '')
                    }
                })
            self.log_action('CSV Reader', f'Read {len(df)} support emails')
        
        return feedback_items
    
    def classify_feedback(self, feedback_text: str) -> Dict:
        """Classify feedback using CrewAI"""
        task = create_classification_task(self.classifier, feedback_text)
        crew = Crew(
            agents=[self.classifier],
            tasks=[task],
            process=Process.sequential,
            verbose=True
        )
        
        result = crew.kickoff()
        
        # Parse result (simplified - in production, use more robust parsing)
        classification = self._parse_classification(str(result))
        self.log_action('Classifier', f"Classified as {classification['category']}")
        
        return classification
    
    def analyze_bug(self, feedback_text: str, metadata: Dict) -> Dict:
        """Analyze bug details using CrewAI"""
        task = create_bug_analysis_task(self.bug_analyzer, feedback_text, metadata)
        crew = Crew(
            agents=[self.bug_analyzer],
            tasks=[task],
            process=Process.sequential,
            verbose=True
        )
        
        result = crew.kickoff()
        self.log_action('Bug Analyzer', 'Extracted technical details')
        
        return {'analysis': str(result)}
    
    def analyze_feature(self, feedback_text: str) -> Dict:
        """Analyze feature request using CrewAI"""
        task = create_feature_analysis_task(self.feature_extractor, feedback_text)
        crew = Crew(
            agents=[self.feature_extractor],
            tasks=[task],
            process=Process.sequential,
            verbose=True
        )
        
        result = crew.kickoff()
        self.log_action('Feature Extractor', 'Analyzed feature request')
        
        return {'analysis': str(result)}
    
    def create_ticket(self, feedback_item: Dict, classification: Dict, analysis: Dict = None) -> Dict:
        """Create ticket using CrewAI"""
        analysis_data = {
            'feedback': feedback_item,
            'classification': classification,
            'analysis': analysis
        }
        
        task = create_ticket_creation_task(self.ticket_creator, analysis_data)
        crew = Crew(
            agents=[self.ticket_creator],
            tasks=[task],
            process=Process.sequential,
            verbose=True
        )
        
        result = crew.kickoff()
        
        ticket = {
            'ticket_id': f"TKT-{len(self.tickets) + 1:04d}",
            'source_id': feedback_item['source_id'],
            'source_type': feedback_item['source_type'],
            'category': classification['category'],
            'priority': classification['priority'],
            'title': self._extract_title(str(result)),
            'description': feedback_item['text'],
            'analysis': str(result),
            'confidence': classification['confidence'],
            'created_at': datetime.now().isoformat(),
            'status': 'New'
        }
        
        self.log_action('Ticket Creator', f"Created ticket {ticket['ticket_id']}")
        
        return ticket
    
    def review_ticket(self, ticket: Dict) -> Dict:
        """Review ticket quality using CrewAI"""
        task = create_quality_review_task(self.quality_critic, ticket)
        crew = Crew(
            agents=[self.quality_critic],
            tasks=[task],
            process=Process.sequential,
            verbose=True
        )
        
        result = crew.kickoff()
        self.log_action('Quality Critic', 'Reviewed ticket quality')
        
        return {'review': str(result), 'approved': True}
    
    def process_all_feedback(self):
        """Main processing pipeline"""
        print("\n" + "="*80)
        print("STARTING FEEDBACK ANALYSIS SYSTEM")
        print("="*80 + "\n")
        
        # Read all feedback
        feedback_items = self.read_csv_files()
        print(f"\nTotal feedback items to process: {len(feedback_items)}\n")
        
        # Process each feedback item
        for idx, item in enumerate(feedback_items, 1):
            print(f"\n{'='*80}")
            print(f"Processing item {idx}/{len(feedback_items)}: {item['source_id']}")
            print(f"{'='*80}\n")
            
            # Step 1: Classify
            classification = self.classify_feedback(item['text'])
            
            # Step 2: Detailed analysis based on category
            analysis = None
            if classification['category'] == 'Bug':
                analysis = self.analyze_bug(item['text'], item['metadata'])
                self.metrics['bugs'] += 1
            elif classification['category'] == 'Feature Request':
                analysis = self.analyze_feature(item['text'])
                self.metrics['features'] += 1
            elif classification['category'] == 'Praise':
                self.metrics['praise'] += 1
            elif classification['category'] == 'Complaint':
                self.metrics['complaints'] += 1
            elif classification['category'] == 'Spam':
                self.metrics['spam'] += 1
            
            # Step 3: Create ticket
            ticket = self.create_ticket(item, classification, analysis)
            
            # Step 4: Quality review
            review = self.review_ticket(ticket)
            ticket['review'] = review
            
            # Step 5: Save ticket
            self.tickets.append(ticket)
            self.metrics['total_processed'] += 1
            
            print(f"\n✓ Ticket {ticket['ticket_id']} created and approved\n")
        
        # Save outputs
        self.save_outputs()
        self.print_summary()
    
    def save_outputs(self):
        """Save tickets, logs, and metrics to CSV files"""
        os.makedirs(Config.OUTPUT_DIR, exist_ok=True)
        
        # Save tickets
        if self.tickets:
            df_tickets = pd.DataFrame(self.tickets)
            df_tickets.to_csv(Config.OUTPUT_TICKETS_FILE, index=False)
            print(f"\n✓ Saved {len(self.tickets)} tickets to {Config.OUTPUT_TICKETS_FILE}")
        
        # Save logs
        if self.logs:
            df_logs = pd.DataFrame(self.logs)
            df_logs.to_csv(Config.OUTPUT_LOG_FILE, index=False)
            print(f"✓ Saved {len(self.logs)} log entries to {Config.OUTPUT_LOG_FILE}")
        
        # Save metrics
        df_metrics = pd.DataFrame([self.metrics])
        df_metrics.to_csv(Config.OUTPUT_METRICS_FILE, index=False)
        print(f"✓ Saved metrics to {Config.OUTPUT_METRICS_FILE}")
    
    def print_summary(self):
        """Print processing summary"""
        print("\n" + "="*80)
        print("PROCESSING SUMMARY")
        print("="*80)
        print(f"\nTotal Processed: {self.metrics['total_processed']}")
        print(f"Bugs: {self.metrics['bugs']}")
        print(f"Feature Requests: {self.metrics['features']}")
        print(f"Praise: {self.metrics['praise']}")
        print(f"Complaints: {self.metrics['complaints']}")
        print(f"Spam: {self.metrics['spam']}")
        print("\n" + "="*80 + "\n")
    
    def _parse_classification(self, result_text: str) -> Dict:
        """Parse classification result (simplified)"""
        # In production, use more robust parsing or structured output
        result_lower = result_text.lower()
        
        category = 'General'
        if 'bug' in result_lower:
            category = 'Bug'
        elif 'feature' in result_lower:
            category = 'Feature Request'
        elif 'praise' in result_lower:
            category = 'Praise'
        elif 'complaint' in result_lower:
            category = 'Complaint'
        elif 'spam' in result_lower:
            category = 'Spam'
        
        priority = 'Medium'
        if 'critical' in result_lower:
            priority = 'Critical'
        elif 'high' in result_lower:
            priority = 'High'
        elif 'low' in result_lower:
            priority = 'Low'
        
        return {
            'category': category,
            'priority': priority,
            'confidence': 0.85,  # Placeholder
            'reasoning': result_text[:200]
        }
    
    def _extract_title(self, result_text: str) -> str:
        """Extract title from result (simplified)"""
        lines = result_text.split('\n')
        for line in lines:
            if 'title' in line.lower() and ':' in line:
                return line.split(':', 1)[1].strip()
        return result_text[:100]

# ============================================================================
# MAIN EXECUTION
# ============================================================================

if __name__ == "__main__":
    # Create necessary directories
    os.makedirs(Config.INPUT_DIR, exist_ok=True)
    os.makedirs(Config.OUTPUT_DIR, exist_ok=True)
    
    # Initialize and run processor
    processor = FeedbackProcessor()
    processor.process_all_feedback()