import os

routes = [
    ("assistant", "AI Assistant", "Primary conversational workspace."),
    ("research", "Research Hub", "Research Intelligence Center."),
    ("academic", "Academic Hub", "Study Management Center."),
    ("career", "Career Hub", "Career Intelligence Platform."),
    ("coding", "Coding Studio", "AI Development Environment."),
    ("interview", "Interview Simulator", "AI Mock Interview Platform."),
    ("goals", "Goal Planner", "Autonomous Goal Execution Center."),
    ("graph", "Knowledge Graph", "Neo4j Visualization Center."),
    ("memory", "Memory Vault", "Long-Term Memory System."),
    ("analytics", "Analytics", "Personal Intelligence Dashboard."),
    ("settings", "Settings", "System Configuration.")
]

base_path = "v:/AURA/frontend/src/app"

template = """"use client";

import {{ motion }} from "framer-motion";
import {{ useState, useEffect }} from "react";
import ChatInterface from "@/components/ChatInterface";

export default function {component_name}() {{
  const [isConnected, setIsConnected] = useState(false);

  useEffect(() => {{
    const checkConnection = async () => {{
      try {{
        const res = await fetch("http://localhost:8000/health");
        if (res.ok) {{
          setIsConnected(true);
        }}
      }} catch (error) {{
        console.error("Backend not reachable");
      }}
    }};

    checkConnection();
    const interval = setInterval(() => {{
      if (!isConnected) {{
        checkConnection();
      }}
    }}, 2000);

    return () => clearInterval(interval);
  }}, [isConnected]);

  return (
    <div className="flex flex-col p-8 h-full">
      <motion.h1 
        initial={{ opacity: 0, y: -20 }}
        animate={{ opacity: 1, y: 0 }}
        className="text-3xl font-bold text-transparent bg-clip-text bg-gradient-to-r from-primary to-secondary mb-4"
      >
        {title}
      </motion.h1>
      <motion.p 
        initial={{ opacity: 0 }}
        animate={{ opacity: 1 }}
        transition={{ delay: 0.1 }}
        className="text-muted-foreground mb-8"
      >
        {description}
      </motion.p>
      
      {{!isConnected ? (
        <motion.div 
          initial={{ opacity: 0, scale: 0.95 }}
          animate={{ opacity: 1, scale: 1 }}
          transition={{ delay: 0.2 }}
          className="flex-1 rounded-2xl bg-card border border-white/10 p-8 shadow-lg relative overflow-hidden flex flex-col items-center justify-center group"
        >
          <div className="absolute inset-0 bg-gradient-to-br from-primary/5 via-transparent to-accent/5 pointer-events-none" />
          <div className="w-16 h-16 rounded-full border-2 border-primary/50 border-t-primary animate-spin mb-4" />
          <p className="text-xl font-medium text-primary z-10">
            Module initializing...
          </p>
          <p className="text-sm text-muted-foreground mt-2 z-10 group-hover:text-white transition-colors">
            Establishing connection to AURA-X backend systems.
          </p>
        </motion.div>
      ) : (
        <motion.div 
          initial={{ opacity: 0, scale: 0.95 }}
          animate={{ opacity: 1, scale: 1 }}
          transition={{ delay: 0.2 }}
          className="flex-1 rounded-2xl bg-card border border-primary/20 p-8 shadow-lg relative overflow-hidden flex flex-col items-start justify-start"
        >
          <div className="absolute inset-0 bg-gradient-to-br from-primary/5 via-transparent to-accent/5 pointer-events-none" />
          <div className="flex items-center gap-3 mb-6 w-full">
            <div className="w-3 h-3 rounded-full bg-green-500 animate-pulse shadow-[0_0_10px_rgba(34,197,94,0.5)]" />
            <h2 className="text-2xl font-bold text-white z-10 flex-1">
              Module Active
            </h2>
          </div>
          <p className="text-muted-foreground z-10">
            Connection established. {title} systems are online and ready for input.
          </p>
          
          <ChatInterface />
          
        </motion.div>
      )}}
    </div>
  );
}}
"""

for route, title, desc in routes:
    dir_path = os.path.join(base_path, route)
    os.makedirs(dir_path, exist_ok=True)
    
    component_name = "".join(word.capitalize() for word in route.split("-")) + "Page"
    if route == "assistant": component_name = "AIAssistantPage"
    
    file_path = os.path.join(dir_path, "page.tsx")
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(template.format(component_name=component_name, title=title, description=desc))

print("Created 11 route skeletons.")
