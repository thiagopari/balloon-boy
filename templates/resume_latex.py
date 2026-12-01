"""
LaTeX Resume Template - Using Thiago's EXACT Original Format
Only change: Updated escape_latex() to handle math mode
"""

RESUME_TEMPLATE = r"""\documentclass[10pt,letterpaper]{article}
\usepackage[margin=0.5in,top=0.5in,bottom=0.5in]{geometry}
\usepackage{enumitem}
\usepackage{titlesec}
\usepackage{hyperref}
\usepackage{times}

\pagenumbering{gobble}

% Ultra-tight section formatting
\titleformat{\section}{\normalsize\bfseries\uppercase}{}{0em}{}[\titlerule]
\titlespacing{\section}{0pt}{4pt}{1pt}

% Minimal itemize spacing
\setlist[itemize]{leftmargin=10pt, nosep, topsep=0pt, itemsep=0pt, parsep=0pt}

\setlength{\parskip}{0pt}
\setlength{\parindent}{0pt}

\begin{document}

% Header (smaller font but keep full content)
\begin{center}
{\Huge\textbf{Thiago Pari}} \\[2pt]
\small Boston, MA $|$ 347-409-0333 $|$ parimaquera.t@northeastern.edu $|$
\href{https://linkedin.com/in/thiago-pari}{linkedin.com/in/thiago-pari} $|$ \href{https://thiagopari.github.io/ThiagoPari}{thiagopari.github.io/ThiagoPari}
\end{center}
\vspace{0pt}

\section{Education}

\vspace{4pt}
\textbf{Northeastern University} \hfill May 2027 \\
\textit{Master's, Robotics} \hfill GPA: 3.5
\begin{itemize}
    \item \textbf{Relevant Coursework:} Mobile Robotics, Robotics Sensing and Navigation, Machine Learning, Robot Mechanics and Control
\end{itemize}
\vspace{0pt}

\noindent
\textbf{New York University} \hfill May 2025 \\
\textit{Bachelor's, Economics and Mathematics} \hfill GPA: 3.6
\begin{itemize}
    \item \textbf{Relevant Coursework:} Honors Analysis II, Differential Geometry, Numerical Analysis, Ordinary Differential Equations, Linear Algebra, Complex Analysis, Fourier Analysis Applied to Linear PDEs
\end{itemize}

\section{Skills}

\vspace{4pt}
\textbf{Programming:} Python, TypeScript/JavaScript, C++, Go, MATLAB, SQL, C, VBA\\
\textbf{Web/Full-Stack:} FastAPI, React, Next.js, WebSocket, REST APIs, PostgreSQL, Tailwind CSS\\
\textbf{Robotics:} ROS2, State estimation, Sensor fusion, LLM integration, Inverse/Forward Kinematics\\
\textbf{Tools \& Platforms:} Git, GCP, Docker, Nginx, Gazebo, Fusion 360, Blender, Linux | \textbf{Languages:} English, Spanish

\section{Projects}

%%% PROJECT 1 %%%
\vspace{4pt}
\textbf{PROJECT1_LOCATION} \hfill \textbf{PROJECT1_LOCATION_DETAIL} \\
\textit{\small PROJECT1_TITLE} \hfill \textit{\small PROJECT1_DATE}
\begin{itemize}
PROJECT1_BULLETS
\end{itemize}
\vspace{1pt}

%%% PROJECT 2 %%%
\textbf{PROJECT2_LOCATION} \hfill \textbf{PROJECT2_LOCATION_DETAIL} \\
\textit{\small PROJECT2_TITLE} \hfill \textit{\small PROJECT2_DATE}
\begin{itemize}
PROJECT2_BULLETS
\end{itemize}
\vspace{1pt}

%%% PROJECT 3 %%%
\textbf{PROJECT3_LOCATION} \hfill \textbf{PROJECT3_LOCATION_DETAIL} \\
\textit{\small PROJECT3_TITLE} \hfill \textit{\small PROJECT3_DATE}
\begin{itemize}
PROJECT3_BULLETS
\end{itemize}
\vspace{1pt}

\section{Professional Experience}
\vspace{4pt}
\noindent
\textbf{Citi} \hfill \textbf{New York, NY} \\
\textit{Summer Financial Analyst} \hfill June 2024 -- August 2024
\begin{itemize}
    \item Automated daily reporting workflows by developing Excel VBA macros, reducing processing time by 50\% and eliminating manual data collection errors
    \item Identified non-compliant EUC documentation, implementing quality assurance reviews that reduced Core-IT non-compliance by 34\%
    \item Collaborated cross-functionally with risk management and legal teams to ensure data integrity and regulatory compliance
\end{itemize}
\vspace{0pt}

\noindent
\textbf{New York University} \hfill \textbf{New York, NY} \\
\textit{Central Office Intern} \hfill January 2023 -- May 2024
\begin{itemize}
    \item Managed database operations for 100,000+ entries across Service Link and StarRez systems, ensuring data accuracy and system reliability
    \item Developed efficient workflows for processing student applications, improving response time and service quality for 10,000+ students
\end{itemize}

\end{document}
"""


def create_tailored_resume(
    project1_id: str,
    project2_id: str, 
    project3_id: str,
    project1_variant: str = "full",
    project2_variant: str = "full",
    project3_variant: str = "full"
) -> str:
    """
    Create 1-page LaTeX resume with 3 selected projects
    
    AUTOMATIC BULLET LIMITING: Takes only first 3 bullets from each project
    """
    from data.projects_database import get_project_info
    
    # Get project info
    proj1 = get_project_info(project1_id, project1_variant)
    proj2 = get_project_info(project2_id, project2_variant)
    proj3 = get_project_info(project3_id, project3_variant)
    
    if not proj1 or not proj2 or not proj3:
        raise ValueError(f"Invalid project IDs")
    
    resume = RESUME_TEMPLATE
    
    # Replace placeholders (longest first to avoid substring issues!)
    
    # PROJECT 1 - Take 4 bullets (most relevant project)
    resume = resume.replace("PROJECT1_LOCATION_DETAIL", "Boston, MA")
    resume = resume.replace("PROJECT1_LOCATION", "Northeastern University")
    resume = resume.replace("PROJECT1_TITLE", proj1["name"])
    resume = resume.replace("PROJECT1_DATE", proj1["dates"])
    bullets1 = proj1["bullets"][:4]  # 4 bullets for top project
    bullets1_latex = "\n".join(f"    \\item {escape_latex(b)}" for b in bullets1)
    resume = resume.replace("PROJECT1_BULLETS", bullets1_latex)
    
    # PROJECT 2 - Take 4 bullets (second most relevant)
    resume = resume.replace("PROJECT2_LOCATION_DETAIL", "Boston, MA")
    resume = resume.replace("PROJECT2_LOCATION", "Northeastern University")
    resume = resume.replace("PROJECT2_TITLE", proj2["name"])
    resume = resume.replace("PROJECT2_DATE", proj2["dates"])
    bullets2 = proj2["bullets"][:4]  # 4 bullets for second project
    bullets2_latex = "\n".join(f"    \\item {escape_latex(b)}" for b in bullets2)
    resume = resume.replace("PROJECT2_BULLETS", bullets2_latex)
    
    # PROJECT 3 - Take 3 bullets (third project)
    resume = resume.replace("PROJECT3_LOCATION_DETAIL", "Boston, MA")
    resume = resume.replace("PROJECT3_LOCATION", "Northeastern University")
    resume = resume.replace("PROJECT3_TITLE", proj3["name"])
    resume = resume.replace("PROJECT3_DATE", proj3["dates"])
    bullets3 = proj3["bullets"][:3]  # 3 bullets for third project
    bullets3_latex = "\n".join(f"    \\item {escape_latex(b)}" for b in bullets3)
    resume = resume.replace("PROJECT3_BULLETS", bullets3_latex)
    
    return resume


def escape_latex(text: str) -> str:
    """
    Escape special LaTeX characters while preserving math mode
    """
    import re
    
    # Find all math mode sections
    math_sections = []
    pattern = r'\$[^$]+\$'
    
    # Placeholder: ONLY letters and numbers (no {, }, _, etc.)
    counter = [0]  # Use list to modify in nested function
    
    def save_math(match):
        placeholder = f"XMATHX{counter[0]}XENDX"
        math_sections.append((placeholder, match.group(0)))
        counter[0] += 1
        return placeholder
    
    text_with_placeholders = re.sub(pattern, save_math, text)
    
    # Escape special characters
    replacements = {
        '%': '\\%',
        '&': '\\&',
        '$': '\\$',
        '#': '\\#',
        '_': '\\_',
        '{': '\\{',
        '}': '\\}',
        '~': '\\textasciitilde{}',
        '^': '\\textasciicircum{}',
    }
    
    for char, escaped in replacements.items():
        text_with_placeholders = text_with_placeholders.replace(char, escaped)
    
    # Restore math sections
    for placeholder, math_text in math_sections:
        text_with_placeholders = text_with_placeholders.replace(placeholder, math_text)
    
    return text_with_placeholders