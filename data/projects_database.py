"""
Projects Database for Resume Tailoring
All your projects with variations for different job types
"""

PROJECTS_DATABASE = {
    "fleet-dashboard": {
    "name": "Real-Time Robot Fleet Management Dashboard",
    "dates": "January 2026 – Present",
    "location": "Northeastern University, Boston, MA",
    "categories": ["web-dev", "full-stack", "frontend", "backend", "real-time"],
    "keywords": [
        # Frontend/Web
        "react", "typescript", "javascript", "nextjs", "vite", "web development",
        "frontend", "ui", "ux", "three.js", "3d visualization", "webgl",
        # Backend
        "fastapi", "python", "backend", "rest api", "websocket", "real-time",
        "api design", "async", "uvicorn",
        # Database (if implemented)
        "postgresql", "postgres", "timescaledb", "sql", "database design",
        # DevOps/Deployment
        "docker", "gcp", "google cloud", "deployment", "ci/cd", "cloud",
        # Real-time/Systems
        "websocket", "real-time data", "streaming", "pub/sub", "event-driven",
        # Integration
        "ros2", "robotics", "full-stack", "system integration"
    ],
    "bullet_points": {
        "full": [
            "Built real-time robot fleet monitoring dashboard using React, TypeScript, and WebSocket, displaying live telemetry from multiple simulated robots with sub-100ms latency and Three.js 3D trajectory visualization.",
            "Designed RESTful API with FastAPI managing robot state, mission queuing, and telemetry streaming, implementing WebSocket broadcasts for real-time updates to connected clients.",
            "Implemented interactive 3D visualization using Three.js and React Three Fiber, rendering robot positions, orientations, and trajectories with camera controls and dynamic scene updates.",
            "Deployed containerized full-stack application to Google Cloud Platform using Docker, implementing proper environment configuration and external accessibility for portfolio demonstration."
        ],
        "fullstack_focus": [
            "Architected complete full-stack application with React/TypeScript frontend, Python FastAPI backend, and WebSocket real-time communication, demonstrating modern web development practices and scalable system design.",
            "Built responsive web interface with real-time data visualization, status cards, alert system, and interactive 3D scene using React hooks and component-based architecture.",
            "Implemented backend API with FastAPI handling WebSocket connections, broadcasting robot telemetry at 10Hz, and providing RESTful endpoints for robot control and historical data queries.",
            "Deployed to Google Cloud Platform with Docker containerization, configured external networking, and implemented proper CORS and security practices for production accessibility."
        ],
        "frontend_focus": [
            "Developed interactive React dashboard with real-time WebSocket integration, rendering live robot telemetry through dynamic status cards, alert notifications, and Three.js 3D visualization.",
            "Built 3D scene using React Three Fiber and Three.js displaying multiple robots with position tracking, orientation indicators, and camera controls enabling 360° viewport navigation.",
            "Implemented responsive UI with component-based architecture, custom hooks for WebSocket state management, and TypeScript interfaces ensuring type safety across application.",
            "Designed user-friendly interface with real-time alerts, battery monitoring, connection status indicators, and fleet statistics dashboard updating at 10Hz without performance degradation."
        ],
        "backend_focus": [
            "Architected FastAPI backend bridging ROS2 and web clients, subscribing to robot topics (/odom, /battery_state, /scan) and broadcasting formatted telemetry via WebSocket to multiple connected clients.",
            "Implemented asynchronous WebSocket server handling concurrent connections with proper connection lifecycle management, automatic cleanup, and broadcast messaging patterns.",
            "Designed data aggregation layer normalizing multi-robot telemetry into unified JSON schema, implementing efficient serialization and 10Hz broadcast rate with minimal latency.",
            "Integrated ROS2 Jazzy with Python async/await patterns using rclpy, coordinating subscription callbacks with WebSocket broadcasts in event-driven architecture."
        ],
        "realtime_focus": [
            "Built real-time data pipeline achieving sub-100ms latency from ROS2 sensor data to browser display through WebSocket streaming, processing telemetry from 5+ concurrent robots.",
            "Implemented efficient broadcast architecture with FastAPI WebSocket manager handling multiple concurrent connections, message serialization, and connection state tracking.",
            "Designed responsive 3D visualization updating at 10Hz using Three.js and requestAnimationFrame, maintaining 60fps rendering performance with dynamic robot position updates.",
            "Architected event-driven system coordinating ROS2 callbacks, WebSocket broadcasts, and React state updates through async patterns ensuring data freshness and UI responsiveness."
        ],
        "deployment_focus": [
            "Deployed full-stack application to Google Cloud Platform using Docker containerization, implementing multi-container architecture with frontend, backend, and ROS2 services.",
            "Configured cloud networking with external IP exposure, proper firewall rules, and CORS policies enabling public portfolio demonstration and interview showcases.",
            "Implemented environment-based configuration supporting local development and cloud deployment with proper secret management and service orchestration.",
            "Documented deployment pipeline with step-by-step instructions for reproducible cloud deployment on GCP, AWS, or Azure infrastructure."
            ]
        }
    },
    "bundle-adjustment": {
    "name": "Convex Bundle Adjustment Robustness Analysis",
    "dates": "September 2025 – December 2025",
    "location": "Northeastern University, Boston, MA",
    "categories": ["computer-vision", "optimization", "3d-reconstruction", "research", "software"],
    "keywords": ["bundle adjustment", "convex optimization", "3d reconstruction", 
                "colmap", "semidefinite programming", "sdp", "c++", "cuda", 
                "computer vision", "slam", "unidepth", "loftr", "feature matching",
                "depth estimation", "numerical analysis", "glomap"],
    "bullet_points": {
        "full": [
            r"Analyzed robustness of XM convex bundle adjustment algorithm through systematic stress-testing with mathematical extremes ($\kappa = 10^{19}$), noise injection (10× signal), and visual degradation, achieving 100% solver success rate with tight SDP relaxation.",
            r"Built end-to-end 3D reconstruction pipeline integrating COLMAP feature extraction, GLOMAP tracking, UniDepth monocular depth estimation, and C++/CUDA XM solver for semidefinite programming relaxations.",
            r"Identified feature extraction as critical pipeline bottleneck through component-wise quantitative analysis, demonstrating failures occur in upstream COLMAP matching (5.7% retention under severe blur) rather than convex optimization (100% success).",
            r"Conducted comparative analysis between classical (SIFT) and learned (LoFTR) feature matchers, demonstrating $15\times$ robustness improvement in structured environments (72.7% vs 4.7% retention) with scene-dependent trade-offs."
        ],
        "research_focus": [
            r"Conducted systematic robustness analysis of XM convex bundle adjustment achieving 100% solver success across extreme numerical stress ($\kappa = 10^{19}$, adversarial matrices) and identifying feature extraction as critical system bottleneck.",
            r"Validated algorithm performance under controlled degradation revealing COLMAP catastrophic failure (5.7% retention), UniDepth graceful degradation (6.8%→17.7%), and XM perfect reliability through component-wise testing.",
            r"Demonstrated 15× robustness improvement using learned features (LoFTR 72.7% vs SIFT 4.7% indoor retention) while characterizing scene-dependent limitations for practical deployment guidance.",
            r"Conducted comparative analysis between classical (SIFT) and learned (LoFTR) feature matchers, demonstrating $15\times$ robustness improvement in structured environments (72.7% vs 4.7% retention) with scene-dependent trade-offs."
        ],
        "software_focus": [
            r"Built end-to-end 3D reconstruction pipeline integrating COLMAP, GLOMAP, monocular depth estimation (UniDepth), and C++/CUDA XM solver for semidefinite programming relaxations.",
            r"Implemented GPU-accelerated evaluation framework using C++/CUDA for optimization with Python vision modules, enabling systematic robustness testing across degradation parameters.",
            r"Developed automated testing harness with quantitative metrics (match retention, depth error, solver tightness) and reproducible Google Colab implementation for algorithm validation.",
            r"Conducted comparative analysis between classical (SIFT) and learned (LoFTR) feature matchers, demonstrating $15\times$ robustness improvement in structured environments (72.7% vs 4.7% retention) with scene-dependent trade-offs."
        ],
        "cv_focus": [
            r"Characterized feature matching robustness comparing classical (COLMAP/SIFT) versus learned (LoFTR) approaches, revealing 15× improvement in structured environments with scene-dependent performance trade-offs.",
            r"Validated monocular depth estimation (UniDepth) under systematic blur demonstrating graceful degradation (6.8%→17.7% error) maintaining geometric fidelity for 3D reconstruction applications.",
            r"Built complete vision pipeline from feature extraction through depth estimation to convex optimization, identifying upstream vision as dominant failure mode through quantitative bottleneck analysis.",
            r"Conducted comparative analysis between classical (SIFT) and learned (LoFTR) feature matchers, demonstrating $15\times$ robustness improvement in structured environments (72.7% vs 4.7% retention) with scene-dependent trade-offs."
        ],
        "optimization_focus": [
            r"Validated semidefinite programming robustness achieving 100% tight relaxations (rank ≤ 3) across extreme numerical conditions including ill-conditioned matrices ($\kappa = 10^{19}$), adversarial inputs, and large-scale problems.",
            r"Analyzed convex optimization guarantees for bundle adjustment demonstrating theoretical properties (no local minima, global optimality) translate to practical reliability under real-world degradation scenarios.",
            r"Implemented stress testing across mathematical extremes (non-PSD matrices, zero matrices, contradictory constraints) validating interior-point solver maintains numerical stability through careful implementation.",
            r"Conducted comparative analysis between classical (SIFT) and learned (LoFTR) feature matchers, demonstrating $15\times$ robustness improvement in structured environments (72.7% vs 4.7% retention) with scene-dependent trade-offs."
            ]
        }
    },
    
    "ekf-localization": {
    "name": "Multi-Sensor Fusion Localization for Mobile Robotics",
    "dates": "November 2025 – Present",
    "location": "Northeastern University, Boston, MA",
    "categories": ["robotics", "state-estimation", "sensor-fusion", "software", "controls"],
    "keywords": ["extended kalman filter", "sensor fusion", "ros2", "localization", 
                "imu", "gps", "lidar", "odometry", "state estimation", "navigation",
                "icp", "scan matching", "point cloud", "ukf", "covariance"],
    "bullet_points": {
        "full": [
            "Implemented Extended Kalman Filter (EKF) and Unscented Kalman Filter (UKF) for real-time robot localization, achieving 28.8% error reduction (0.204m vs 1.283m RMS) compared to dead reckoning baseline through multi-sensor fusion.",
            "Developed robust ICP-based scan matching module with multi-resolution alignment, trimmed correspondence rejection (removing worst 30% matches), and outlier filtering achieving 96% convergence success rate and sub-centimeter accuracy.",
            "Integrated multi-sensor fusion combining wheel odometry (50Hz), IMU heading (100Hz), simulated GPS (1Hz), and LiDAR scan matching (5-10Hz) with asynchronous sequential measurement updates handling variable sensor rates.",
            "Built comprehensive ROS2 system with real-time trajectory visualization, covariance ellipse rendering, and quantitative performance metrics for sensor fusion evaluation and algorithm comparison."
        ],
        "controls_focus": [
            "Implemented Extended Kalman Filter from scratch for 3-state robot localization, deriving differential drive motion model with Jacobian linearization, covariance propagation, and dual measurement models for GPS/IMU fusion.",
            "Achieved 28.8% error reduction in position estimation through multi-sensor fusion, validated with quantitative metrics and real-time uncertainty visualization in ROS2/Gazebo simulation environment.",
            "Developed GPS outage handling demonstrating graceful degradation with covariance growth visualization, automatic recovery when measurements resume, and bounded error under sensor dropout conditions."
        ],
        "software_focus": [
            "Built comprehensive ROS2 system with trajectory visualization, covariance analysis, and quantitative performance metrics for sensor fusion evaluation.",
            "Developed robust ICP-based scan matching module with multi-resolution alignment and outlier rejection, processing point clouds in real-time.",
            "Implemented modular architecture supporting multiple filter types (EKF, UKF) with unified interface for algorithm comparison."
        ],
        "research_focus": [
            "Conducted systematic validation comparing Extended Kalman Filter and Unscented Kalman Filter approaches, analyzing linearization effects and computational costs for mobile robot localization.",
            "Characterized system behavior under sensor degradation (GPS outages, IMU drift) demonstrating bounded error growth and automatic recovery, validating filter robustness for real-world deployment.",
            "Quantified sensor fusion performance achieving 28.8% error reduction versus dead reckoning baseline through comprehensive metrics logging (RMS error, max error, convergence rate)."
        ],
        "vision_focus": [
            "Implemented point-to-line ICP algorithm for 2D LiDAR scan matching with trimmed correspondence rejection, achieving 96% convergence success and sub-centimeter registration accuracy.",
            "Developed efficient point cloud processing pipeline with KD-tree nearest neighbor search, voxel downsampling (0.02m resolution), and early termination achieving 10-30ms processing per scan.",
            "Integrated LiDAR scan matching measurements with Extended Kalman Filter through proper covariance estimation from residual errors and correspondence inlier ratios."
            ]
        }
    },
    "quadruped-robot": {
        "name": "Quadruped Robot: Terrain-Adaptive Quadruped Robot with EKF Localization",
        "dates": "October 2025 – Present",
        "location": "Northeastern University, Boston, MA",
        "categories": ["robotics", "controls", "mechanical", "state-estimation", "machine-learning", "software"],
        "keywords": ["quadruped", "gait generation", "inverse kinematics", "extended kalman filter",
                    "state estimation", "ros2", "ekf", "leg odometry", "trajectory planning", 
                    "servo control", "sensor fusion", "imu", "machine learning", "terrain classification",
                    "cnn", "fusion 360", "embedded systems"],
        "bullet_points": {
            "full": [
                "Implemented Extended Kalman Filter fusing proprioceptive leg odometry with BNO055 IMU data, achieving 71% error reduction in position estimation (0.243m vs 0.857m baseline) over 50-step trajectory at 50Hz update rate.",
                "Architected modular ROS2 software stack with 4 packages (description, control, state estimation, classification) implementing inverse kinematics, multi-gait generation, and sensor fusion for 12-DOF quadruped robot.",
                "Developed real-time terrain classification system using 1D CNN on IMU vibration signatures, targeting 85-90% accuracy across 6 terrain types to enable adaptive gait control for robust locomotion.",
                "Designed custom sensor mounting system integrating IMU, Raspberry Pi, and power electronics into quadruped body using Fusion 360, implementing vibration isolation achieving 60-70% damping reduction."
            ],
            "controls_focus": [
                "Implemented Extended Kalman Filter fusing proprioceptive leg odometry with BNO055 IMU data, achieving 71% error reduction in position estimation (0.243m vs 0.857m baseline) over 50-step trajectory at 50Hz update rate.",
                "Developed real-time gait controller generating Bezier curve foot trajectories for multiple patterns (trot, walk, bound, pace) with terrain-adaptive parameters, validated at 50Hz in RViz simulation.",
                "Derived forward and inverse kinematics for 3-DOF legs using Denavit-Hartenberg parameters, implementing geometric IK solver achieving <0.1mm endpoint accuracy for precise foot trajectory control.",
                "Implemented proprioceptive odometry using inverse differential kinematics to estimate body velocity from joint encoder feedback, integrated with IMU orientation for complete 6-DOF pose estimation."
            ],
            "software_focus": [
                "Architected modular ROS2 software stack with 4 packages (description, control, state estimation, classification) implementing inverse kinematics, multi-gait generation, and sensor fusion for 12-DOF quadruped robot.",
                "Built ROS2 Jazzy simulation environment with URDF modeling and RViz visualization, validating kinematics and gait generation before hardware integration to accelerate development cycle.",
                "Designed real-time state estimation pipeline achieving 50Hz update rate through efficient Jacobian computation and optimized matrix operations in Python/NumPy.",
                "Implemented proprioceptive odometry using inverse differential kinematics to estimate body velocity from joint encoder feedback, integrated with IMU orientation for complete 6-DOF pose estimation."
            ],
            "mechanical_focus": [
                "Designed custom sensor mounting system integrating IMU, Raspberry Pi, and power electronics into quadruped body using Fusion 360, OpenSCAD, and boolean CAD operations for single-piece structural assembly.",
                "Engineered vibration-isolated IMU mount using mechanical damping principles (foam interface achieving 60-70% reduction), mitigating 50-300Hz servo vibrations that corrupt MEMS sensor readings during locomotion.",
                "Created integrated mounting features via boolean union operations in Fusion 360, eliminating separate plates and reducing part count while maintaining serviceability and thermal management requirements.",
                "Implemented proprioceptive odometry using inverse differential kinematics to estimate body velocity from joint encoder feedback, integrated with IMU orientation for complete 6-DOF pose estimation."            
            ],
            "ml_focus": [
                "Developed real-time terrain classification system using 1D CNN on IMU vibration signatures, targeting 85-90% accuracy across 6 terrain types to enable adaptive gait control for robust locomotion.",
                "Built complete ML pipeline from data collection (labeled terrain walking) through feature extraction and CNN training to embedded deployment, demonstrating practical ML engineering beyond notebook prototyping.",
                "Designed edge ML pipeline deploying 1D CNN terrain classifier on Raspberry Pi 4, processing 100Hz IMU streams in real-time (10Hz inference) using ONNX-optimized models",
                "Implemented proprioceptive odometry using inverse differential kinematics to estimate body velocity from joint encoder feedback, integrated with IMU orientation for complete 6-DOF pose estimation."
            ],
            "embedded_focus": [
                "Integrated embedded system combining Raspberry Pi 4, Arduino Nano, BNO055 IMU, PCA9685 PWM driver, and 12 servos with multi-rail power distribution (5V, 6V) and I2C communication architecture.",
                "Designed multi-voltage power distribution system using XL4015 buck converters (5V @ 3A, 6V @ 5A), calculated power budget for 25-minute runtime, and implemented thermal management with 5mm component spacing.",
                "Architected distributed processing system with I2C bus (shared between PCA9685 and BNO055), USB serial (Pi-Arduino), and proper grounding topology ensuring reliable inter-component communication.",
                "Implemented proprioceptive odometry using inverse differential kinematics to estimate body velocity from joint encoder feedback, integrated with IMU orientation for complete 6-DOF pose estimation."
            ],
            "systems_focus": [
                "Built terrain-adaptive quadruped robot spanning mechanical design (Fusion 360), embedded systems (Pi + Arduino), sensor fusion (EKF), and machine learning (terrain classification) demonstrating complete robotics development cycle.",
                "Conducted power budget analysis determining 2200mAh battery capacity for 25-minute runtime, selected buck converter ratings for 8A peak load, and specified wire gauges (16-26 AWG) based on current requirements.",
                "Identified and mitigated BNO055 IMU vibration sensitivity through mechanical damping and software filtering, researching industrial alternatives and documenting upgrade paths showing component selection awareness.",
                "Implemented proprioceptive odometry using inverse differential kinematics to estimate body velocity from joint encoder feedback, integrated with IMU orientation for complete 6-DOF pose estimation."
            ]
        }
    },
    """ 
    BALLOON BOY - Unified Project Entry
    Complete AI-Powered Animatronic Desktop Assistant
    Hardware + Software + Integration
    """

    "balloon-boy" : {
        "name": "Balloon Boy: AI-Powered Animatronic Desktop Assistant",
        "dates": "October 2025 – Present",
        "location": "Northeastern University, Boston, MA",
        "categories": ["mechatronics", "ai", "embedded", "software", "mechanical", "full-stack"],
        "keywords": [
            # AI/Software
            "gpt-4o", "agentic ai", "function calling", "chromadb", "vector database",
            "sqlite", "selenium", "browser automation", "llm", "openai", "python",
            "api integration", "nlp", "memory systems",
            # Embedded/Hardware  
            "esp32", "arduino", "embedded systems", "i2s audio", "servo control",
            "pca9685", "pwm", "microcontroller", "serial communication",
            # Mechanical
            "four-bar linkage", "kinematic design", "fusion 360", "cad", "mechanical design",
            "dual-axis mechanism", "animatronic",
            # Computer Vision
            "opencv", "face tracking", "computer vision", "real-time processing",
            # Integration
            "voice interface", "speech recognition", "full-stack", "system integration"
        ],
        "bullet_points": {
            # FULL VERSION (4 bullets) - Shows complete system
            "full": [
                "Designed 14-inch AI-powered animatronic with custom dual-axis eye mechanism controlled by four servos through spatial four-bar linkages, integrated with ESP32-CAM, Arduino Nano, and I2S audio pipeline for natural interaction.",
                "Built agentic AI system integrating GPT-4o with autonomous tool use across 6 capabilities (web search, browser automation via Selenium, .py file creation), implementing function calling framework with ChromaDB/SQLite dual-memory architecture.",
                "Developed complete voice interaction pipeline using Whisper speech recognition, GPT-4o natural language processing, and text-to-speech synthesis, synchronized with face tracking for eye contact during conversations.",
                "Implemented Selenium-based browser automation with DOM element analysis achieving 95%+ reliability and 250x cost reduction versus vision-based methods, enabling autonomous web research and task completion."
            ],
            
            # AI/SOFTWARE FOCUS (3 bullets) - Emphasize AI brain
            "ai_focus": [
                "Built agentic AI desktop assistant with GPT-4o implementing autonomous tool selection through function calling, achieving 99/% execution accuracy across web search, browser automation, and file operations.",
                "Implemented dual-memory architecture combining ChromaDB vector embeddings for episodic conversation search with SQLite for structured user facts, enabling context-aware personalized responses.",
                "Developed Selenium WebDriver integration for intelligent browser automation with HTML DOM parsing and CSS selector targeting, achieving 250x cost efficiency versus vision-based control approaches.",
                "Implemented intelligent query routing algorithm with complexity scoring across 10+ heuristics (length penalty, multi-step detection, reasoning indicators), achieving optimal model selection balancing cost and performance for 80/20 local/API distribution."
            ],
            
            # SOFTWARE ENGINEERING FOCUS (3 bullets)
            "software_focus": [
                "Architected modular agentic AI system with clear separation: LLM orchestration layer, memory persistence layer (ChromaDB + SQLite), and tool execution layer supporting dynamic registration of 6+ autonomous capabilities.",
                "Designed hybrid local/cloud LLM deployment with intelligent query routing between local inference (Gemma 2 9B via Ollama) and cloud API (GPT-4o), achieving 8x cost optimization.",
                "Implemented Selenium-based browser automation pipeline with DOM element analysis, form filling, and data extraction, replacing vision-based control with structural web interaction.",
                "Implemented intelligent query routing algorithm with complexity scoring across 10+ heuristics (length penalty, multi-step detection, reasoning indicators), achieving optimal model selection balancing cost and performance for 80/20 local/API distribution."
            ],
            
            # EMBEDDED SYSTEMS FOCUS (3 bullets)
            "embedded_focus": [
                "Developed distributed embedded architecture with ESP32-CAM handling video streaming and audio I/O, Arduino Nano managing servo control via PCA9685 PWM driver, and laptop-based AI processing over WiFi.",
                "Implemented I2S audio pipeline integrating INMP441 MEMS microphone and MAX98357A amplifier for voice interaction with real-time speech recognition and synchronized servo control for lip-sync animation.",
                "Designed multi-component power distribution system with buck converters, proper voltage regulation (3.3V, 5V, 6V rails), and thermal management for ESP32-CAM, Arduino, servos, and audio components.",
                "Implemented intelligent query routing algorithm with complexity scoring across 10+ heuristics (length penalty, multi-step detection, reasoning indicators), achieving optimal model selection balancing cost and performance for 80/20 local/API distribution."
            ],
            
            # MECHANICAL/MECHATRONICS FOCUS (3 bullets)
            "mechanical_focus": [
                "Designed custom dual-axis eye mechanism using spatial four-bar linkages achieving symmetric ±30° range of motion, modeled in Fusion 360 with kinematic simulation for natural eye tracking behavior.",
                "Engineered complete mechanical assembly integrating 4 servos, camera optics, electronics mounting, and cable routing in compact 14-inch animatronic form factor using Fusion 360 and Blender mesh manipulation.",
                "Implemented real-time face tracking using OpenCV with smooth servo interpolation generating natural eye contact during AI-driven conversations, synchronizing mechanical response with conversational flow."
            ],
            
            # FULL-STACK/INTEGRATION FOCUS (3 bullets)
            "fullstack_focus": [
                "Built end-to-end AI desktop assistant spanning mechanical design (dual-axis eye linkages), embedded systems (ESP32 + Arduino + I2S audio), AI processing (GPT-4o with 6 tools), and web automation (Selenium).",
                "Integrated complete voice interaction pipeline: Whisper STT → GPT-4o processing with tool use → TTS synthesis → servo-animated physical response, demonstrating hardware-software co-design.",
                "Developed Selenium-based browser automation with intelligent DOM analysis enabling autonomous web research, form filling, and data extraction with 99% reliability and 250x cost efficiency."
            ],
            
            # COMPUTER VISION FOCUS (3 bullets)
            "cv_focus": [
                "Implemented real-time face tracking system using OpenCV achieving 30fps processing, computing face centroid coordinates to drive dual-axis servo control for natural eye contact during interaction.",
                "Developed ESP32-CAM video streaming pipeline with WiFi transmission to laptop-based processing, enabling computer vision algorithms for face detection and tracking in animatronic control loop.",
                "Built agentic AI system with GPT-4o integrating computer vision (face tracking), natural language processing (conversation), and browser automation (Selenium) for complete desktop assistant capabilities."
            ]
        }
    }
}

# Copy this entire block and paste it into your PROJECTS_DATABASE,
# replacing both the old "balloon-boy" and "balloon-boy-ai" entries

# Job type to project priority mapping
JOB_TYPE_PREFERENCES = {
    "web-dev": ["fleet-dashboard", "balloon-boy", "bundle-adjustment", "quadruped-robot"],
    "full-stack": ["fleet-dashboard", "balloon-boy", "ekf-localization", "quadruped-robot"],
    "frontend": ["fleet-dashboard", "balloon-boy", "bundle-adjustment", "quadruped-robot"],
    "backend": ["fleet-dashboard", "balloon-boy", "ekf-localization", "quadruped-robot"],
    "ai": ["balloon-boy", "fleet-dashboard", "quadruped-robot", "bundle-adjustment"],
    # Software/Full-Stack roles - prioritize dashboard
    "software": ["robot-fleet-dashboard", "ekf-localization", "quadruped-robot", "balloon-boy", "bundle-adjustment"],
    "full-stack": ["robot-fleet-dashboard", "balloon-boy", "ekf-localization", "quadruped-robot", "bundle-adjustment"],
    "backend": ["robot-fleet-dashboard", "balloon-boy", "ekf-localization", "quadruped-robot", "bundle-adjustment"],
    "frontend": ["robot-fleet-dashboard", "balloon-boy", "ekf-localization", "quadruped-robot", "bundle-adjustment"],
    
    # DevOps/Cloud roles
    "devops": ["robot-fleet-dashboard", "ekf-localization", "quadruped-robot", "balloon-boy", "bundle-adjustment"],
    "cloud": ["robot-fleet-dashboard", "ekf-localization", "quadruped-robot", "balloon-boy", "bundle-adjustment"],
    
    # Real-time systems
    "real-time": ["robot-fleet-dashboard", "ekf-localization", "quadruped-robot", "balloon-boy", "bundle-adjustment"],
    
    # Robotics (include dashboard for software-heavy robotics roles)
    "robotics-software": ["robot-fleet-dashboard", "quadruped-robot", "ekf-localization", "balloon-boy", "bundle-adjustment"],
    
    # AI/ML roles - prioritize AI projects
    "ai": ["balloon-boy", "quadruped-robot", "bundle-adjustment", "robot-fleet-dashboard", "ekf-localization"],
    "machine-learning": ["quadruped-robot", "balloon-boy", "bundle-adjustment", "robot-fleet-dashboard", "ekf-localization"],
    
    # Controls/State Estimation
    "controls": ["quadruped-robot", "ekf-localization", "balloon-boy", "robot-fleet-dashboard", "bundle-adjustment"],
    "state-estimation": ["quadruped-robot", "ekf-localization", "balloon-boy", "robot-fleet-dashboard", "bundle-adjustment"],
    
    # Computer Vision
    "computer-vision": ["bundle-adjustment", "balloon-boy", "ekf-localization", "quadruped-robot", "robot-fleet-dashboard"],
    
    # Mechanical/Mechatronics
    "mechatronics": ["quadruped-robot", "balloon-boy", "ekf-localization", "robot-fleet-dashboard", "bundle-adjustment"],
    "mechanical": ["quadruped-robot", "balloon-boy", "ekf-localization", "robot-fleet-dashboard", "bundle-adjustment"],
    
    # Embedded/Hardware
    "embedded": ["quadruped-robot", "balloon-boy", "ekf-localization", "robot-fleet-dashboard", "bundle-adjustment"],
    
    # General
    "robotics-general": ["quadruped-robot", "ekf-localization", "balloon-boy", "robot-fleet-dashboard", "bundle-adjustment"]
}

def get_project_info(project_id: str, variant: str = "full") -> dict:
    """
    Get project information
    
    Args:
        project_id: Project identifier
        variant: Which bullet point variant to use
                 ("full", "mechanical_focus", "software_focus", etc.)
    
    Returns:
        Project information dict
    """
    project = PROJECTS_DATABASE.get(project_id)
    if not project:
        return None
    
    # Get appropriate bullet points
    bullets = project["bullet_points"].get(variant, project["bullet_points"]["full"])
    
    return {
        "name": project["name"],
        "dates": project["dates"],
        "location": project["location"],
        "bullets": bullets,
        "categories": project["categories"],
        "keywords": project["keywords"]
    }

def get_all_projects() -> dict:
    """Get all available projects"""
    return PROJECTS_DATABASE

def get_projects_for_job_type(job_type: str, count: int = 3) -> list:
    """
    Get recommended projects for a job type
    
    Args:
        job_type: Type of job (e.g., "mechatronics", "software", "controls")
        count: Number of projects to return (default 3 for resume)
        
    Returns:
        List of project IDs in priority order
    """
    preferences = JOB_TYPE_PREFERENCES.get(job_type, JOB_TYPE_PREFERENCES["robotics-general"])
    return preferences[:count]