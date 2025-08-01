#!/usr/bin/env python3
"""
AI Prompt Generator - Enhanced Version

A comprehensive GUI application for generating AI prompts across various categories
with enhanced functionality, error handling, and extensibility.

Author: AI Prompt Generator Team
Version: 2.0.0
Date: August 2025
License: MIT
"""

import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from tkinter import scrolledtext
import random
import json
import logging
import os
from datetime import datetime
from typing import Dict, List, Any, Optional
from dataclasses import dataclass, asdict
import threading
from pathlib import Path

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('prompt_generator.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

@dataclass
class PromptConfig:
    """Configuration class for prompt generation settings"""
    default_topic: str = ""
    default_prompt_type: str = "Creative Writing"
    window_geometry: str = "800x600"
    theme: str = "clam"
    auto_save: bool = False
    max_history: int = 50
    
class ConfigManager:
    """Manages application configuration"""
    
    def __init__(self, config_file: str = "config.json"):
        self.config_file = Path(config_file)
        self.config = PromptConfig()
        self.load_config()
    
    def load_config(self) -> None:
        """Load configuration from file"""
        try:
            if self.config_file.exists():
                with open(self.config_file, 'r', encoding='utf-8') as f:
                    config_data = json.load(f)
                    # Update config with loaded data
                    for key, value in config_data.items():
                        if hasattr(self.config, key):
                            setattr(self.config, key, value)
                logger.info("Configuration loaded successfully")
        except Exception as e:
            logger.error(f"Failed to load configuration: {e}")
    
    def save_config(self) -> None:
        """Save current configuration to file"""
        try:
            with open(self.config_file, 'w', encoding='utf-8') as f:
                json.dump(asdict(self.config), f, indent=2)
            logger.info("Configuration saved successfully")
        except Exception as e:
            logger.error(f"Failed to save configuration: {e}")

class PromptHistory:
    """Manages prompt generation history"""
    
    def __init__(self, max_history: int = 50):
        self.max_history = max_history
        self.history: List[Dict[str, Any]] = []
        self.history_file = Path("prompt_history.json")
        self.load_history()
    
    def add_prompt(self, topic: str, prompt_type: str, prompt: str) -> None:
        """Add a prompt to history"""
        entry = {
            "timestamp": datetime.now().isoformat(),
            "topic": topic,
            "type": prompt_type,
            "prompt": prompt
        }
        
        self.history.insert(0, entry)
        
        # Limit history size
        if len(self.history) > self.max_history:
            self.history = self.history[:self.max_history]
        
        self.save_history()
    
    def load_history(self) -> None:
        """Load history from file"""
        try:
            if self.history_file.exists():
                with open(self.history_file, 'r', encoding='utf-8') as f:
                    self.history = json.load(f)
        except Exception as e:
            logger.error(f"Failed to load history: {e}")
            self.history = []
    
    def save_history(self) -> None:
        """Save history to file"""
        try:
            with open(self.history_file, 'w', encoding='utf-8') as f:
                json.dump(self.history, f, indent=2)
        except Exception as e:
            logger.error(f"Failed to save history: {e}")
    
    def get_recent_topics(self, count: int = 10) -> List[str]:
        """Get recently used topics"""
        topics = []
        for entry in self.history:
            if entry["topic"] not in topics:
                topics.append(entry["topic"])
            if len(topics) >= count:
                break
        return topics

class PromptTemplateManager:
    """Manages prompt templates and generation logic"""
    
    def __init__(self):
        self.templates = self._initialize_templates()
        self.sample_topics = self._initialize_sample_topics()
    
    def _initialize_sample_topics(self) -> List[str]:
        """Initialize sample topics"""
        return [
            "Artificial Intelligence", "Climate Change", "Space Exploration",
            "Quantum Computing", "Sustainable Energy", "Virtual Reality",
            "Blockchain Technology", "Mental Health", "Remote Work",
            "Gene Editing", "Cybersecurity", "Social Media Impact",
            "Electric Vehicles", "Urban Planning", "Ocean Conservation",
            "Renewable Energy", "Digital Privacy", "Automation",
            "Biotechnology", "Smart Cities", "Data Analytics",
            "Machine Learning", "IoT Devices", "5G Technology",
            "Cryptocurrency", "Telemedicine", "Robotics"
        ]
    
    def _initialize_templates(self) -> Dict[str, Dict[str, Any]]:
        """Initialize prompt templates with enhanced variety"""
        return {
            "Creative Writing": {
                "template": "Write a {genre} story about {topic} that explores {theme}. Include {element} as a key plot device and focus on {character_type} as the protagonist.",
                "genres": ["science fiction", "fantasy", "mystery", "thriller", "romance", "horror", "historical fiction", "dystopian"],
                "themes": ["redemption", "sacrifice", "discovery", "transformation", "survival", "identity", "justice", "love"],
                "elements": ["an unexpected twist", "a moral dilemma", "a hidden truth", "a time constraint", "an unlikely alliance", "a forbidden secret"],
                "character_types": ["an unlikely hero", "a conflicted villain", "a wise mentor", "a rebellious youth", "an outsider"]
            },
            "Educational": {
                "template": "Create a comprehensive lesson plan about {topic} for {level} students. Focus on {aspect} and include {activity}. Ensure the lesson addresses {learning_style} learners.",
                "levels": ["elementary", "middle school", "high school", "college", "graduate", "professional development"],
                "aspects": ["practical applications", "historical context", "theoretical foundations", "real-world examples", "future implications", "ethical considerations"],
                "activities": ["hands-on experiments", "group discussions", "case studies", "interactive presentations", "problem-solving exercises", "peer teaching"],
                "learning_styles": ["visual", "auditory", "kinesthetic", "reading/writing", "multimodal"]
            },
            "Business Analysis": {
                "template": "Analyze the impact of {topic} on {industry}. Consider {factor} and provide recommendations for {goal}. Include {analysis_type} analysis.",
                "industries": ["technology", "healthcare", "finance", "retail", "manufacturing", "education", "entertainment", "agriculture"],
                "factors": ["market trends", "consumer behavior", "regulatory changes", "competitive landscape", "technological disruption", "economic conditions"],
                "goals": ["growth strategy", "risk mitigation", "innovation", "cost optimization", "market expansion", "digital transformation"],
                "analysis_types": ["SWOT", "PEST", "Porter's Five Forces", "value chain", "gap", "competitive"]
            },
            "Research Question": {
                "template": "Investigate how {topic} affects {subject} in the context of {field}. Consider {methodology} approach and examine {timeframe} trends.",
                "subjects": ["human behavior", "environmental systems", "economic patterns", "social structures", "technological advancement", "organizational dynamics"],
                "fields": ["psychology", "ecology", "economics", "sociology", "computer science", "public health", "education"],
                "methodologies": ["quantitative", "qualitative", "mixed-methods", "experimental", "observational", "longitudinal", "cross-sectional"],
                "timeframes": ["current", "historical", "projected future", "comparative temporal"]
            },
            "Debate Topic": {
                "template": "Debate whether {topic} should be {position} considering {perspective}. Address {concern} and evaluate {stakeholder} interests.",
                "positions": ["regulated", "promoted", "restricted", "mandated", "subsidized", "privatized", "nationalized"],
                "perspectives": ["ethical", "economic", "social", "environmental", "political", "cultural", "technological"],
                "concerns": ["long-term consequences", "equity issues", "implementation challenges", "unintended effects", "cost-benefit ratio"],
                "stakeholders": ["consumer", "industry", "government", "environmental", "international"]
            },
            "Problem Solving": {
                "template": "Develop a solution for {problem} related to {topic} that addresses {constraint} while achieving {objective}. Use {approach} methodology.",
                "problems": ["inefficiency", "accessibility", "sustainability", "scalability", "security", "quality", "cost", "user experience"],
                "constraints": ["budget limitations", "time restrictions", "resource availability", "technical limitations", "regulatory compliance", "stakeholder buy-in"],
                "objectives": ["improved performance", "user satisfaction", "cost reduction", "environmental impact", "market penetration", "innovation"],
                "approaches": ["design thinking", "lean startup", "agile", "systems thinking", "root cause analysis", "brainstorming"]
            },
            "Interview Question": {
                "template": "For a {role} position, ask about experience with {topic} focusing on {skill} and {scenario}. Evaluate {competency}.",
                "roles": ["project manager", "data scientist", "software engineer", "marketing director", "operations analyst", "product manager", "UX designer"],
                "skills": ["problem-solving", "leadership", "technical expertise", "communication", "strategic thinking", "collaboration", "adaptability"],
                "scenarios": ["challenging project", "team conflict", "resource limitation", "deadline pressure", "stakeholder management", "failure recovery"],
                "competencies": ["decision-making ability", "learning agility", "emotional intelligence", "innovation", "resilience"]
            },
            "Discussion Starter": {
                "template": "Start a conversation about {topic} by exploring {angle} and considering {question_type} questions about {aspect}. Encourage {interaction_style}.",
                "angles": ["controversial aspects", "future possibilities", "historical parallels", "cultural differences", "personal experiences", "global perspectives"],
                "question_types": ["what if", "how might", "why do you think", "what would happen if", "how has", "what could"],
                "aspects": ["societal impact", "individual choices", "global implications", "ethical considerations", "practical applications", "emotional responses"],
                "interaction_styles": ["respectful debate", "collaborative exploration", "creative brainstorming", "reflective discussion", "analytical thinking"]
            },
            "Technical Explanation": {
                "template": "Explain {topic} for {audience} covering {concept} with emphasis on {focus}. Include {example_type} examples and address {complexity_level}.",
                "audiences": ["beginners", "intermediate users", "experts", "non-technical stakeholders", "students", "professionals"],
                "concepts": ["fundamental principles", "implementation details", "best practices", "common pitfalls", "advanced techniques", "industry standards"],
                "focuses": ["practical application", "theoretical understanding", "troubleshooting", "optimization", "security considerations", "scalability"],
                "example_types": ["real-world", "simplified", "step-by-step", "comparative", "visual", "interactive"],
                "complexity_levels": ["basic concepts", "intermediate applications", "advanced implementations", "expert-level nuances"]
            },
            "Comparison Analysis": {
                "template": "Compare and contrast {topic} with {alternative} considering {criteria}. Evaluate {factor} for both options and provide {recommendation_type}.",
                "alternatives": ["traditional methods", "competing technologies", "alternative approaches", "previous versions", "industry standards", "emerging solutions"],
                "criteria": ["effectiveness", "cost-benefit", "ease of implementation", "long-term viability", "user experience", "scalability"],
                "factors": ["advantages and disadvantages", "use cases", "performance metrics", "adoption barriers", "future potential", "risk factors"],
                "recommendation_types": ["situational guidance", "best practices", "implementation roadmap", "decision framework", "risk assessment"]
            }
        }
    
    def get_prompt_types(self) -> List[str]:
        """Get available prompt types"""
        return list(self.templates.keys())
    
    def generate_prompt(self, topic: str, prompt_type: str) -> str:
        """Generate a prompt based on topic and type"""
        if prompt_type not in self.templates:
            raise ValueError(f"Unknown prompt type: {prompt_type}")
        
        template_data = self.templates[prompt_type]
        template = template_data["template"]
        
        # Replace placeholders with random choices
        for key, values in template_data.items():
            if key != "template" and isinstance(values, list):
                placeholder = f"{{{key}}}"
                if placeholder in template:
                    template = template.replace(placeholder, random.choice(values))
        
        # Replace topic placeholder
        template = template.replace("{topic}", topic)
        
        return template
    
    def get_random_topic(self) -> str:
        """Get a random topic"""
        return random.choice(self.sample_topics)

class PromptGeneratorGUI:
    """Enhanced GUI for the Prompt Generator application"""
    
    def __init__(self, root: tk.Tk):
        self.root = root
        self.config_manager = ConfigManager()
        self.template_manager = PromptTemplateManager()
        self.history = PromptHistory(self.config_manager.config.max_history)
        
        self._setup_window()
        self._setup_styles()
        self._create_widgets()
        self._setup_bindings()
        
        logger.info("Prompt Generator GUI initialized")
    
    def _setup_window(self) -> None:
        """Configure the main window"""
        self.root.title("AI Prompt Generator - Enhanced Edition")
        self.root.geometry(self.config_manager.config.window_geometry)
        self.root.minsize(600, 500)
        
        # Center the window
        self.root.update_idletasks()
        x = (self.root.winfo_screenwidth() - self.root.winfo_reqwidth()) // 2
        y = (self.root.winfo_screenheight() - self.root.winfo_reqheight()) // 2
        self.root.geometry(f"+{x}+{y}")
        
        # Configure grid weights for responsiveness
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
    
    def _setup_styles(self) -> None:
        """Configure ttk styles"""
        self.style = ttk.Style()
        self.style.theme_use(self.config_manager.config.theme)
        
        # Custom styles
        self.style.configure('Title.TLabel', font=('Arial', 18, 'bold'))
        self.style.configure('Heading.TLabel', font=('Arial', 12, 'bold'))
        self.style.configure('Generate.TButton', font=('Arial', 10, 'bold'))
    
    def _create_widgets(self) -> None:
        """Create and arrange all GUI widgets"""
        # Main container
        self.main_frame = ttk.Frame(self.root, padding="20")
        self.main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        self.main_frame.columnconfigure(1, weight=1)
        self.main_frame.rowconfigure(4, weight=1)
        
        self._create_header()
        self._create_input_section()
        self._create_output_section()
        self._create_button_section()
        self._create_status_bar()
    
    def _create_header(self) -> None:
        """Create the header section"""
        title_label = ttk.Label(
            self.main_frame, 
            text="AI Prompt Generator", 
            style='Title.TLabel'
        )
        title_label.grid(row=0, column=0, columnspan=3, pady=(0, 20))
        
        subtitle_label = ttk.Label(
            self.main_frame,
            text="Generate creative and engaging prompts for various purposes",
            font=('Arial', 10, 'italic')
        )
        subtitle_label.grid(row=1, column=0, columnspan=3, pady=(0, 20))
    
    def _create_input_section(self) -> None:
        """Create the input section with topic and type selection"""
        # Topic input frame
        topic_frame = ttk.LabelFrame(self.main_frame, text="Topic Configuration", padding="10")
        topic_frame.grid(row=2, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 10))
        topic_frame.columnconfigure(1, weight=1)
        
        # Topic input
        ttk.Label(topic_frame, text="Enter Topic:", style='Heading.TLabel').grid(
            row=0, column=0, sticky=tk.W, padx=(0, 10), pady=(0, 5)
        )
        
        self.topic_var = tk.StringVar(value=self.config_manager.config.default_topic)
        self.topic_entry = ttk.Entry(
            topic_frame, 
            textvariable=self.topic_var, 
            font=('Arial', 11)
        )
        self.topic_entry.grid(row=0, column=1, sticky=(tk.W, tk.E), padx=(0, 10), pady=(0, 5))
        
        # Random topic button
        self.random_btn = ttk.Button(
            topic_frame, 
            text="Random Topic", 
            command=self.random_topic
        )
        self.random_btn.grid(row=0, column=2, pady=(0, 5))
        
        # Recent topics
        ttk.Label(topic_frame, text="Recent Topics:", style='Heading.TLabel').grid(
            row=1, column=0, sticky=tk.W, padx=(0, 10), pady=(5, 0)
        )
        
        self.recent_topics_var = tk.StringVar()
        self.recent_topics_combo = ttk.Combobox(
            topic_frame,
            textvariable=self.recent_topics_var,
            values=self.history.get_recent_topics(),
            state='readonly',
            font=('Arial', 10)
        )
        self.recent_topics_combo.grid(row=1, column=1, sticky=(tk.W, tk.E), padx=(0, 10), pady=(5, 0))
        self.recent_topics_combo.bind('<<ComboboxSelected>>', self._on_recent_topic_selected)
        
        # Prompt type selection
        type_frame = ttk.LabelFrame(self.main_frame, text="Prompt Configuration", padding="10")
        type_frame.grid(row=3, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 10))
        type_frame.columnconfigure(1, weight=1)
        
        ttk.Label(type_frame, text="Prompt Type:", style='Heading.TLabel').grid(
            row=0, column=0, sticky=tk.W, padx=(0, 10)
        )
        
        self.type_var = tk.StringVar(value=self.config_manager.config.default_prompt_type)
        self.type_combo = ttk.Combobox(
            type_frame,
            textvariable=self.type_var,
            values=self.template_manager.get_prompt_types(),
            state='readonly',
            font=('Arial', 11)
        )
        self.type_combo.grid(row=0, column=1, sticky=(tk.W, tk.E), padx=(0, 10))
        
        # Generate button
        self.generate_btn = ttk.Button(
            type_frame,
            text="Generate Prompt",
            command=self.generate_prompt,
            style='Generate.TButton'
        )
        self.generate_btn.grid(row=0, column=2)
    
    def _create_output_section(self) -> None:
        """Create the output section"""
        output_frame = ttk.LabelFrame(self.main_frame, text="Generated Prompt", padding="10")
        output_frame.grid(row=4, column=0, columnspan=3, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 10))
        output_frame.columnconfigure(0, weight=1)
        output_frame.rowconfigure(0, weight=1)
        
        self.output_text = scrolledtext.ScrolledText(
            output_frame,
            wrap=tk.WORD,
            font=('Arial', 11),
            height=15
        )
        self.output_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
    
    def _create_button_section(self) -> None:
        """Create the button section"""
        button_frame = ttk.Frame(self.main_frame)
        button_frame.grid(row=5, column=0, columnspan=3, pady=(10, 0))
        
        # Action buttons
        ttk.Button(button_frame, text="Copy to Clipboard", command=self.copy_to_clipboard).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Save to File", command=self.save_to_file).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Clear", command=self.clear_output).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="History", command=self.show_history).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Settings", command=self.show_settings).pack(side=tk.LEFT, padx=5)
    
    def _create_status_bar(self) -> None:
        """Create the status bar"""
        self.status_var = tk.StringVar(value="Ready")
        self.status_bar = ttk.Label(
            self.main_frame,
            textvariable=self.status_var,
            relief=tk.SUNKEN,
            anchor=tk.W
        )
        self.status_bar.grid(row=6, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(10, 0))
    
    def _setup_bindings(self) -> None:
        """Setup event bindings"""
        self.topic_entry.bind('<Return>', lambda e: self.generate_prompt())
        self.root.bind('<Control-g>', lambda e: self.generate_prompt())
        self.root.bind('<Control-s>', lambda e: self.save_to_file())
        self.root.bind('<Control-c>', lambda e: self.copy_to_clipboard())
        self.root.protocol("WM_DELETE_WINDOW", self._on_closing)
        
        # Focus on topic entry
        self.topic_entry.focus()
    
    def _on_recent_topic_selected(self, event) -> None:
        """Handle recent topic selection"""
        selected_topic = self.recent_topics_var.get()
        if selected_topic:
            self.topic_var.set(selected_topic)
    
    def _update_status(self, message: str) -> None:
        """Update status bar message"""
        self.status_var.set(message)
        self.root.update_idletasks()
    
    def random_topic(self) -> None:
        """Select a random topic"""
        try:
            topic = self.template_manager.get_random_topic()
            self.topic_var.set(topic)
            self._update_status(f"Random topic selected: {topic}")
            logger.info(f"Random topic selected: {topic}")
        except Exception as e:
            logger.error(f"Error selecting random topic: {e}")
            messagebox.showerror("Error", f"Failed to select random topic: {str(e)}")
    
    def generate_prompt(self) -> None:
        """Generate a prompt based on current settings"""
        try:
            topic = self.topic_var.get().strip()
            
            if not topic:
                messagebox.showwarning("Input Required", "Please enter a topic first!")
                self.topic_entry.focus()
                return
            
            if len(topic) < 2:
                messagebox.showwarning("Invalid Topic", "Topic must be at least 2 characters long!")
                self.topic_entry.focus()
                return
            
            prompt_type = self.type_var.get()
            
            self._update_status("Generating prompt...")
            
            # Generate the main prompt
            prompt = self.template_manager.generate_prompt(topic, prompt_type)
            
            # Generate follow-up questions
            follow_ups = self._generate_follow_ups(topic, prompt_type)
            
            # Format output
            output = self._format_output(topic, prompt_type, prompt, follow_ups)
            
            # Display output
            self.output_text.delete(1.0, tk.END)
            self.output_text.insert(1.0, output)
            
            # Add to history
            self.history.add_prompt(topic, prompt_type, prompt)
            
            # Update recent topics
            self.recent_topics_combo['values'] = self.history.get_recent_topics()
            
            self._update_status(f"Prompt generated successfully for: {topic}")
            logger.info(f"Prompt generated: {topic} - {prompt_type}")
            
        except Exception as e:
            logger.error(f"Error generating prompt: {e}")
            messagebox.showerror("Error", f"Failed to generate prompt: {str(e)}")
            self._update_status("Error generating prompt")
    
    def _format_output(self, topic: str, prompt_type: str, prompt: str, follow_ups: List[str]) -> str:
        """Format the output text"""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        output = f"Generated {prompt_type} Prompt\n"
        output += f"Topic: {topic}\n"
        output += f"Generated at: {timestamp}\n"
        output += "=" * 60 + "\n\n"
        output += f"MAIN PROMPT:\n{prompt}\n\n"
        
        if follow_ups:
            output += "FOLLOW-UP QUESTIONS:\n"
            for i, question in enumerate(follow_ups, 1):
                output += f"{i}. {question}\n"
            output += "\n"
        
        output += "TIPS FOR USE:\n"
        output += "• Customize the prompt to fit your specific needs\n"
        output += "• Use the follow-up questions to deepen your exploration\n"
        output += "• Consider different perspectives and approaches\n"
        output += "• Feel free to combine elements from multiple prompts\n"
        
        return output
    
    def _generate_follow_ups(self, topic: str, prompt_type: str) -> List[str]:
        """Generate contextual follow-up questions"""
        base_questions = {
            "Creative Writing": [
                f"What unique perspective could you bring to {topic}?",
                "How would different characters react to this scenario?",
                "What unexpected challenges could arise in this story?",
                "How can you make the setting more immersive?"
            ],
            "Educational": [
                f"What are the key learning objectives for {topic}?",
                "How can you make this topic engaging for different learning styles?",
                "What real-world applications can students explore?",
                "How can you assess student understanding effectively?"
            ],
            "Business Analysis": [
                f"What are the key metrics to measure success in {topic}?",
                "Who are the main stakeholders affected by this analysis?",
                "What are the potential risks and mitigation strategies?",
                "How does this align with current market trends?"
            ],
            "Research Question": [
                f"What existing literature relates to {topic}?",
                "What data sources would be most valuable for this research?",
                "How can the findings be applied practically?",
                "What are the ethical considerations for this research?"
            ],
            "Debate Topic": [
                f"What are the strongest counterarguments regarding {topic}?",
                "What evidence supports each side of the debate?",
                "How do cultural perspectives influence this debate?",
                "What would be the consequences of each position?"
            ],
            "Problem Solving": [
                f"What are the root causes of issues related to {topic}?",
                "What resources are needed for implementation?",
                "How can success be measured and monitored?",
                "What are potential unintended consequences?"
            ],
            "Interview Question": [
                f"How does experience with {topic} relate to the role?",
                "What specific examples demonstrate relevant skills?",
                "How would you assess cultural fit alongside technical skills?",
                "What follow-up questions would reveal deeper insights?"
            ],
            "Discussion Starter": [
                f"What personal experiences relate to {topic}?",
                "How has this topic evolved over time?",
                "What future developments might we expect?",
                "How do different generations view this topic?"
            ],
            "Technical Explanation": [
                f"What are common misconceptions about {topic}?",
                "What tools or technologies support this concept?",
                "How can beginners start learning about this?",
                "What are the current industry standards?"
            ],
            "Comparison Analysis": [
                f"What criteria are most important when evaluating {topic}?",
                "How do costs compare between different options?",
                "What are the long-term implications of each choice?",
                "How do user needs influence the comparison?"
            ]
        }
        
        return base_questions.get(prompt_type, [
            f"How can you apply this to {topic}?",
            "What are the key considerations?",
            "What would success look like?"
        ])
    
    def copy_to_clipboard(self) -> None:
        """Copy generated prompt to clipboard"""
        try:
            content = self.output_text.get(1.0, tk.END).strip()
            
            if not content:
                messagebox.showinfo("Nothing to Copy", "Generate a prompt first!")
                return
            
            self.root.clipboard_clear()
            self.root.clipboard_append(content)
            self._update_status("Prompt copied to clipboard")
            messagebox.showinfo("Success", "Prompt copied to clipboard!")
            
        except Exception as e:
            logger.error(f"Error copying to clipboard: {e}")
            messagebox.showerror("Error", f"Failed to copy to clipboard: {str(e)}")
    
    def save_to_file(self) -> None:
        """Save generated prompt to file"""
        try:
            content = self.output_text.get(1.0, tk.END).strip()
            
            if not content:
                messagebox.showinfo("Nothing to Save", "Generate a prompt first!")
                return
            
            filename = filedialog.asksaveasfilename(
                defaultextension=".txt",
                filetypes=[
                    ("Text files", "*.txt"),
                    ("Markdown files", "*.md"),
                    ("All files", "*.*")
                ],
                initialfile=f"prompt_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
            )
            
            if filename:
                with open(filename, 'w', encoding='utf-8') as f:
                    f.write(content)
                self._update_status(f"Prompt saved to {filename}")
                messagebox.showinfo("Success", f"Prompt saved to {filename}")
                logger.info(f"Prompt saved to file: {filename}")
                
        except Exception as e:
            logger.error(f"Error saving file: {e}")
            messagebox.showerror("Error", f"Failed to save file: {str(e)}")
    
    def clear_output(self) -> None:
        """Clear the output text area"""
        self.output_text.delete(1.0, tk.END)
        self._update_status("Output cleared")
    
    def show_history(self) -> None:
        """Show prompt generation history"""
        try:
            history_window = tk.Toplevel(self.root)
            history_window.title("Prompt History")
            history_window.geometry("600x400")
            history_window.transient(self.root)
            history_window.grab_set()
            
            # Create treeview for history
            columns = ("Date", "Topic", "Type")
            tree = ttk.Treeview(history_window, columns=columns, show="headings")
            
            for col in columns:
                tree.heading(col, text=col)
                tree.column(col, width=150)
            
            # Add history entries
            for entry in self.history.history:
                date_str = datetime.fromisoformat(entry["timestamp"]).strftime("%Y-%m-%d %H:%M")
                tree.insert("", "end", values=(date_str, entry["topic"], entry["type"]))
            
            # Scrollbar
            scrollbar = ttk.Scrollbar(history_window, orient="vertical", command=tree.yview)
            tree.configure(yscrollcommand=scrollbar.set)
            
            # Pack widgets
            tree.pack(side="left", fill="both", expand=True)
            scrollbar.pack(side="right", fill="y")
            
            # Double-click to reload prompt
            def on_double_click(event):
                selection = tree.selection()
                if selection:
                    item = tree.item(selection[0])
                    values = item["values"]
                    topic = values[1]
                    prompt_type = values[2]
                    
                    self.topic_var.set(topic)
                    self.type_var.set(prompt_type)
                    history_window.destroy()
                    self.generate_prompt()
            
            tree.bind("<Double-1>", on_double_click)
            
        except Exception as e:
            logger.error(f"Error showing history: {e}")
            messagebox.showerror("Error", f"Failed to show history: {str(e)}")
    
    def show_settings(self) -> None:
        """Show settings dialog"""
        try:
            settings_window = tk.Toplevel(self.root)
            settings_window.title("Settings")
            settings_window.geometry("400x300")
            settings_window.transient(self.root)
            settings_window.grab_set()
            
            # Settings frame
            settings_frame = ttk.LabelFrame(settings_window, text="Configuration", padding="10")
            settings_frame.pack(fill="both", expand=True, padx=10, pady=10)
            
            # Default topic
            ttk.Label(settings_frame, text="Default Topic:").grid(row=0, column=0, sticky="w", pady=5)
            default_topic_var = tk.StringVar(value=self.config_manager.config.default_topic)
            ttk.Entry(settings_frame, textvariable=default_topic_var).grid(row=0, column=1, sticky="ew", pady=5)
            
            # Default prompt type
            ttk.Label(settings_frame, text="Default Prompt Type:").grid(row=1, column=0, sticky="w", pady=5)
            default_type_var = tk.StringVar(value=self.config_manager.config.default_prompt_type)
            ttk.Combobox(
                settings_frame,
                textvariable=default_type_var,
                values=self.template_manager.get_prompt_types(),
                state="readonly"
            ).grid(row=1, column=1, sticky="ew", pady=5)
            
            # Theme
            ttk.Label(settings_frame, text="Theme:").grid(row=2, column=0, sticky="w", pady=5)
            theme_var = tk.StringVar(value=self.config_manager.config.theme)
            ttk.Combobox(
                settings_frame,
                textvariable=theme_var,
                values=self.style.theme_names(),
                state="readonly"
            ).grid(row=2, column=1, sticky="ew", pady=5)
            
            # Max history
            ttk.Label(settings_frame, text="Max History:").grid(row=3, column=0, sticky="w", pady=5)
            max_history_var = tk.IntVar(value=self.config_manager.config.max_history)
            ttk.Spinbox(
                settings_frame,
                from_=10,
                to=500,
                textvariable=max_history_var
            ).grid(row=3, column=1, sticky="ew", pady=5)
            
            settings_frame.columnconfigure(1, weight=1)
            
            # Buttons
            button_frame = ttk.Frame(settings_window)
            button_frame.pack(fill="x", padx=10, pady=10)
            
            def save_settings():
                self.config_manager.config.default_topic = default_topic_var.get()
                self.config_manager.config.default_prompt_type = default_type_var.get()
                self.config_manager.config.theme = theme_var.get()
                self.config_manager.config.max_history = max_history_var.get()
                self.config_manager.save_config()
                
                # Apply theme
                self.style.theme_use(theme_var.get())
                
                settings_window.destroy()
                messagebox.showinfo("Success", "Settings saved successfully!")
            
            ttk.Button(button_frame, text="Save", command=save_settings).pack(side="right", padx=5)
            ttk.Button(button_frame, text="Cancel", command=settings_window.destroy).pack(side="right")
            
        except Exception as e:
            logger.error(f"Error showing settings: {e}")
            messagebox.showerror("Error", f"Failed to show settings: {str(e)}")
    
    def _on_closing(self) -> None:
        """Handle application closing"""
        try:
            # Save current window geometry
            self.config_manager.config.window_geometry = self.root.geometry()
            self.config_manager.save_config()
            
            logger.info("Application closing gracefully")
            self.root.destroy()
            
        except Exception as e:
            logger.error(f"Error during application close: {e}")
            self.root.destroy()

def main():
    """Main function to run the application"""
    try:
        root = tk.Tk()
        app = PromptGeneratorGUI(root)
        root.mainloop()
    except Exception as e:
        logger.error(f"Fatal error: {e}")
        messagebox.showerror("Fatal Error", f"Application failed to start: {str(e)}")

if __name__ == "__main__":
    main()
