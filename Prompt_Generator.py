import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from tkinter import scrolledtext
import random
from datetime import datetime

class PromptGeneratorGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("AI Prompt Generator")
        self.root.geometry("800x600")
        
        # Configure style
        style = ttk.Style()
        style.theme_use('clam')
        
        # Main container
        main_frame = ttk.Frame(root, padding="20")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configure grid weights
        root.columnconfigure(0, weight=1)
        root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        main_frame.rowconfigure(3, weight=1)
        
        # Title
        title_label = ttk.Label(main_frame, text="AI Prompt Generator", 
                               font=('Arial', 18, 'bold'))
        title_label.grid(row=0, column=0, columnspan=3, pady=(0, 20))
        
        # Topic input
        ttk.Label(main_frame, text="Enter Topic:", font=('Arial', 12)).grid(
            row=1, column=0, sticky=tk.W, padx=(0, 10))
        
        self.topic_var = tk.StringVar()
        self.topic_entry = ttk.Entry(main_frame, textvariable=self.topic_var, 
                                    font=('Arial', 11), width=40)
        self.topic_entry.grid(row=1, column=1, sticky=(tk.W, tk.E), padx=(0, 10))
        self.topic_entry.bind('<Return>', lambda e: self.generate_prompt())
        
        # Random topic button
        self.random_btn = ttk.Button(main_frame, text="Random Topic", 
                                    command=self.random_topic)
        self.random_btn.grid(row=1, column=2, sticky=tk.W)
        
        # Prompt type selection
        ttk.Label(main_frame, text="Prompt Type:", font=('Arial', 12)).grid(
            row=2, column=0, sticky=tk.W, pady=(10, 0), padx=(0, 10))
        
        self.prompt_types = [
            "Creative Writing",
            "Educational",
            "Business Analysis",
            "Research Question",
            "Debate Topic",
            "Problem Solving",
            "Interview Question",
            "Discussion Starter",
            "Technical Explanation",
            "Comparison Analysis"
        ]
        
        self.type_var = tk.StringVar(value=self.prompt_types[0])
        self.type_combo = ttk.Combobox(main_frame, textvariable=self.type_var, 
                                      values=self.prompt_types, state='readonly',
                                      font=('Arial', 11), width=38)
        self.type_combo.grid(row=2, column=1, sticky=(tk.W, tk.E), 
                           pady=(10, 0), padx=(0, 10))
        
        # Generate button
        self.generate_btn = ttk.Button(main_frame, text="Generate Prompt", 
                                      command=self.generate_prompt,
                                      style='Accent.TButton')
        self.generate_btn.grid(row=2, column=2, pady=(10, 0), sticky=tk.W)
        
        # Output area
        output_frame = ttk.LabelFrame(main_frame, text="Generated Prompt", 
                                     padding="10")
        output_frame.grid(row=3, column=0, columnspan=3, sticky=(tk.W, tk.E, tk.N, tk.S), 
                         pady=(20, 10))
        output_frame.columnconfigure(0, weight=1)
        output_frame.rowconfigure(0, weight=1)
        
        self.output_text = scrolledtext.ScrolledText(output_frame, wrap=tk.WORD, 
                                                    font=('Arial', 11), height=15)
        self.output_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Button frame
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=4, column=0, columnspan=3, pady=(10, 0))
        
        ttk.Button(button_frame, text="Copy to Clipboard", 
                  command=self.copy_to_clipboard).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Save to File", 
                  command=self.save_to_file).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Clear", 
                  command=self.clear_output).pack(side=tk.LEFT, padx=5)
        
        # Sample topics
        self.sample_topics = [
            "Artificial Intelligence", "Climate Change", "Space Exploration",
            "Quantum Computing", "Sustainable Energy", "Virtual Reality",
            "Blockchain Technology", "Mental Health", "Remote Work",
            "Gene Editing", "Cybersecurity", "Social Media Impact",
            "Electric Vehicles", "Urban Planning", "Ocean Conservation"
        ]
        
        # Prompt templates
        self.prompt_templates = {
            "Creative Writing": {
                "template": "Write a {genre} story about {topic} that explores {theme}. Include {element} as a key plot device.",
                "genres": ["science fiction", "fantasy", "mystery", "thriller", "romance"],
                "themes": ["redemption", "sacrifice", "discovery", "transformation", "survival"],
                "elements": ["an unexpected twist", "a moral dilemma", "a hidden truth", "a time constraint", "an unlikely alliance"]
            },
            "Educational": {
                "template": "Create a comprehensive lesson plan about {topic} for {level} students. Focus on {aspect} and include {activity}.",
                "levels": ["elementary", "middle school", "high school", "college", "professional"],
                "aspects": ["practical applications", "historical context", "theoretical foundations", "real-world examples", "future implications"],
                "activities": ["hands-on experiments", "group discussions", "case studies", "interactive presentations", "problem-solving exercises"]
            },
            "Business Analysis": {
                "template": "Analyze the impact of {topic} on {industry}. Consider {factor} and provide recommendations for {goal}.",
                "industries": ["technology", "healthcare", "finance", "retail", "manufacturing"],
                "factors": ["market trends", "consumer behavior", "regulatory changes", "competitive landscape", "technological disruption"],
                "goals": ["growth strategy", "risk mitigation", "innovation", "cost optimization", "market expansion"]
            },
            "Research Question": {
                "template": "Investigate how {topic} affects {subject} in the context of {field}. Consider {methodology} approach.",
                "subjects": ["human behavior", "environmental systems", "economic patterns", "social structures", "technological advancement"],
                "fields": ["psychology", "ecology", "economics", "sociology", "computer science"],
                "methodologies": ["quantitative", "qualitative", "mixed-methods", "experimental", "observational"]
            },
            "Debate Topic": {
                "template": "Debate whether {topic} should be {position} considering {perspective}. Address {concern} in your argument.",
                "positions": ["regulated", "promoted", "restricted", "mandated", "subsidized"],
                "perspectives": ["ethical", "economic", "social", "environmental", "political"],
                "concerns": ["long-term consequences", "equity issues", "implementation challenges", "unintended effects", "stakeholder interests"]
            },
            "Problem Solving": {
                "template": "Develop a solution for {problem} related to {topic} that addresses {constraint} while achieving {objective}.",
                "problems": ["inefficiency", "accessibility", "sustainability", "scalability", "security"],
                "constraints": ["budget limitations", "time restrictions", "resource availability", "technical limitations", "regulatory compliance"],
                "objectives": ["improved performance", "user satisfaction", "cost reduction", "environmental impact", "market penetration"]
            },
            "Interview Question": {
                "template": "For a {role} position, ask about experience with {topic} focusing on {skill} and {scenario}.",
                "roles": ["project manager", "data scientist", "software engineer", "marketing director", "operations analyst"],
                "skills": ["problem-solving", "leadership", "technical expertise", "communication", "strategic thinking"],
                "scenarios": ["challenging project", "team conflict", "resource limitation", "deadline pressure", "stakeholder management"]
            },
            "Discussion Starter": {
                "template": "Start a conversation about {topic} by exploring {angle} and considering {question_type} questions about {aspect}.",
                "angles": ["controversial aspects", "future possibilities", "historical parallels", "cultural differences", "personal experiences"],
                "question_types": ["what if", "how might", "why do you think", "what would happen if", "how has"],
                "aspects": ["societal impact", "individual choices", "global implications", "ethical considerations", "practical applications"]
            },
            "Technical Explanation": {
                "template": "Explain {topic} for {audience} covering {concept} with emphasis on {focus}. Include {example_type} examples.",
                "audiences": ["beginners", "intermediate users", "experts", "non-technical stakeholders", "students"],
                "concepts": ["fundamental principles", "implementation details", "best practices", "common pitfalls", "advanced techniques"],
                "focuses": ["practical application", "theoretical understanding", "troubleshooting", "optimization", "security considerations"],
                "example_types": ["real-world", "simplified", "step-by-step", "comparative", "visual"]
            },
            "Comparison Analysis": {
                "template": "Compare and contrast {topic} with {alternative} considering {criteria}. Evaluate {factor} for both options.",
                "alternatives": ["traditional methods", "competing technologies", "alternative approaches", "previous versions", "industry standards"],
                "criteria": ["effectiveness", "cost-benefit", "ease of implementation", "long-term viability", "user experience"],
                "factors": ["advantages and disadvantages", "use cases", "performance metrics", "adoption barriers", "future potential"]
            }
        }
        
        # Focus on first entry
        self.topic_entry.focus()
    
    def random_topic(self):
        """Select a random topic from the sample list"""
        topic = random.choice(self.sample_topics)
        self.topic_var.set(topic)
    
    def generate_prompt(self):
        """Generate a prompt based on the topic and selected type"""
        topic = self.topic_var.get().strip()
        
        if not topic:
            messagebox.showwarning("Input Required", "Please enter a topic first!")
            return
        
        prompt_type = self.type_var.get()
        template_data = self.prompt_templates[prompt_type]
        
        # Generate the main prompt
        if prompt_type == "Creative Writing":
            prompt = template_data["template"].format(
                topic=topic,
                genre=random.choice(template_data["genres"]),
                theme=random.choice(template_data["themes"]),
                element=random.choice(template_data["elements"])
            )
        elif prompt_type == "Educational":
            prompt = template_data["template"].format(
                topic=topic,
                level=random.choice(template_data["levels"]),
                aspect=random.choice(template_data["aspects"]),
                activity=random.choice(template_data["activities"])
            )
        elif prompt_type == "Business Analysis":
            prompt = template_data["template"].format(
                topic=topic,
                industry=random.choice(template_data["industries"]),
                factor=random.choice(template_data["factors"]),
                goal=random.choice(template_data["goals"])
            )
        elif prompt_type == "Research Question":
            prompt = template_data["template"].format(
                topic=topic,
                subject=random.choice(template_data["subjects"]),
                field=random.choice(template_data["fields"]),
                methodology=random.choice(template_data["methodologies"])
            )
        elif prompt_type == "Debate Topic":
            prompt = template_data["template"].format(
                topic=topic,
                position=random.choice(template_data["positions"]),
                perspective=random.choice(template_data["perspectives"]),
                concern=random.choice(template_data["concerns"])
            )
        elif prompt_type == "Problem Solving":
            prompt = template_data["template"].format(
                topic=topic,
                problem=random.choice(template_data["problems"]),
                constraint=random.choice(template_data["constraints"]),
                objective=random.choice(template_data["objectives"])
            )
        elif prompt_type == "Interview Question":
            prompt = template_data["template"].format(
                topic=topic,
                role=random.choice(template_data["roles"]),
                skill=random.choice(template_data["skills"]),
                scenario=random.choice(template_data["scenarios"])
            )
        elif prompt_type == "Discussion Starter":
            prompt = template_data["template"].format(
                topic=topic,
                angle=random.choice(template_data["angles"]),
                question_type=random.choice(template_data["question_types"]),
                aspect=random.choice(template_data["aspects"])
            )
        elif prompt_type == "Technical Explanation":
            prompt = template_data["template"].format(
                topic=topic,
                audience=random.choice(template_data["audiences"]),
                concept=random.choice(template_data["concepts"]),
                focus=random.choice(template_data["focuses"]),
                example_type=random.choice(template_data["example_types"])
            )
        elif prompt_type == "Comparison Analysis":
            prompt = template_data["template"].format(
                topic=topic,
                alternative=random.choice(template_data["alternatives"]),
                criteria=random.choice(template_data["criteria"]),
                factor=random.choice(template_data["factors"])
            )
        
        # Add additional context
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        output = f"Generated {prompt_type} Prompt\n"
        output += f"Topic: {topic}\n"
        output += f"Generated at: {timestamp}\n"
        output += "=" * 60 + "\n\n"
        output += f"PROMPT:\n{prompt}\n\n"
        
        # Add follow-up questions
        output += "FOLLOW-UP QUESTIONS:\n"
        follow_ups = self.generate_follow_ups(topic, prompt_type)
        for i, question in enumerate(follow_ups, 1):
            output += f"{i}. {question}\n"
        
        # Display the output
        self.output_text.delete(1.0, tk.END)
        self.output_text.insert(1.0, output)
    
    def generate_follow_ups(self, topic, prompt_type):
        """Generate follow-up questions based on prompt type"""
        follow_ups = []
        
        if prompt_type == "Creative Writing":
            follow_ups = [
                f"What unique perspective could you bring to {topic}?",
                "How would different characters react to this scenario?",
                "What unexpected challenges could arise in this story?"
            ]
        elif prompt_type == "Educational":
            follow_ups = [
                f"What are the key learning objectives for {topic}?",
                "How can you make this topic engaging for different learning styles?",
                "What real-world applications can students explore?"
            ]
        elif prompt_type == "Business Analysis":
            follow_ups = [
                f"What are the key metrics to measure success in {topic}?",
                "Who are the main stakeholders affected by this analysis?",
                "What are the potential risks and mitigation strategies?"
            ]
        elif prompt_type == "Research Question":
            follow_ups = [
                f"What existing literature relates to {topic}?",
                "What data sources would be most valuable for this research?",
                "How can the findings be applied practically?"
            ]
        elif prompt_type == "Debate Topic":
            follow_ups = [
                f"What are the strongest counterarguments regarding {topic}?",
                "What evidence supports each side of the debate?",
                "How do cultural perspectives influence this debate?"
            ]
        elif prompt_type == "Problem Solving":
            follow_ups = [
                f"What are the root causes of issues related to {topic}?",
                "What resources are needed for implementation?",
                "How can success be measured and monitored?"
            ]
        elif prompt_type == "Interview Question":
            follow_ups = [
                f"How does experience with {topic} relate to the role?",
                "What specific examples demonstrate relevant skills?",
                "How would you assess cultural fit alongside technical skills?"
            ]
        elif prompt_type == "Discussion Starter":
            follow_ups = [
                f"What personal experiences relate to {topic}?",
                "How has this topic evolved over time?",
                "What future developments might we expect?"
            ]
        elif prompt_type == "Technical Explanation":
            follow_ups = [
                f"What are common misconceptions about {topic}?",
                "What tools or technologies support this concept?",
                "How can beginners start learning about this?"
            ]
        elif prompt_type == "Comparison Analysis":
            follow_ups = [
                f"What criteria are most important when evaluating {topic}?",
                "How do costs compare between different options?",
                "What are the long-term implications of each choice?"
            ]
        
        return follow_ups
    
    def copy_to_clipboard(self):
        """Copy the generated prompt to clipboard"""
        content = self.output_text.get(1.0, tk.END).strip()
        
        if not content:
            messagebox.showinfo("Nothing to Copy", "Generate a prompt first!")
            return
        
        self.root.clipboard_clear()
        self.root.clipboard_append(content)
        messagebox.showinfo("Success", "Prompt copied to clipboard!")
    
    def save_to_file(self):
        """Save the generated prompt to a text file"""
        content = self.output_text.get(1.0, tk.END).strip()
        
        if not content:
            messagebox.showinfo("Nothing to Save", "Generate a prompt first!")
            return
        
        filename = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")],
            initialfile=f"prompt_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
        )
        
        if filename:
            try:
                with open(filename, 'w', encoding='utf-8') as f:
                    f.write(content)
                messagebox.showinfo("Success", f"Prompt saved to {filename}")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to save file: {str(e)}")
    
    def clear_output(self):
        """Clear the output text area"""
        self.output_text.delete(1.0, tk.END)

# Create and run the application
if __name__ == "__main__":
    root = tk.Tk()
    app = PromptGeneratorGUI(root)
    root.mainloop()