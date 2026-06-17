"use client";

import { motion } from "framer-motion";
import { 
  Target, 
  TrendingUp, 
  BookOpen, 
  Activity, 
  Clock, 
  Brain,
  Lightbulb,
  Zap
} from "lucide-react";

export default function Dashboard() {
  const widgets = [
    { title: "Active Goals", value: "3 In Progress", icon: Target, color: "text-primary", border: "border-primary/20" },
    { title: "Research Progress", value: "85%", icon: BookOpen, color: "text-secondary", border: "border-secondary/20" },
    { title: "Skill Growth", value: "+12% this week", icon: TrendingUp, color: "text-accent", border: "border-accent/20" },
    { title: "Productivity Score", value: "94/100", icon: Activity, color: "text-primary", border: "border-primary/20" },
  ];

  return (
    <div className="flex flex-col p-8 space-y-8 min-h-full">
      {/* Welcome Panel */}
      <motion.div 
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        className="relative overflow-hidden rounded-2xl bg-card border border-white/10 p-8 shadow-lg"
      >
        <div className="absolute inset-0 bg-gradient-to-r from-primary/10 via-transparent to-accent/10 pointer-events-none" />
        <div className="relative z-10 flex flex-col sm:flex-row items-start sm:items-center justify-between">
          <div>
            <h1 className="text-3xl font-bold mb-2">Welcome back, Admin</h1>
            <p className="text-muted-foreground">AURA-X Systems online. All agents are nominal.</p>
          </div>
          <div className="mt-4 sm:mt-0 flex gap-4">
            <button className="px-4 py-2 rounded-md bg-primary/20 text-primary border border-primary/50 hover:bg-primary/30 transition-all shadow-[0_0_15px_rgba(0,229,255,0.2)]">
              Quick Action
            </button>
          </div>
        </div>
      </motion.div>

      {/* Stats Grid */}
      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6">
        {widgets.map((widget, i) => (
          <motion.div
            key={widget.title}
            initial={{ opacity: 0, scale: 0.95 }}
            animate={{ opacity: 1, scale: 1 }}
            transition={{ delay: i * 0.1 }}
            className={`p-6 rounded-xl bg-card border ${widget.border} hover:border-${widget.color.split("-")[1]}/50 transition-colors group relative`}
          >
            <div className="flex justify-between items-start mb-4">
              <div className={`p-3 rounded-lg bg-black/50 backdrop-blur-md border ${widget.border}`}>
                <widget.icon className={`w-5 h-5 ${widget.color}`} />
              </div>
            </div>
            <h3 className="text-muted-foreground text-sm font-medium">{widget.title}</h3>
            <p className="text-2xl font-bold mt-1 text-foreground">{widget.value}</p>
          </motion.div>
        ))}
      </div>

      {/* Main Grid */}
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6 flex-1">
        {/* Left Column - Insights */}
        <motion.div 
          initial={{ opacity: 0, x: -20 }}
          animate={{ opacity: 1, x: 0 }}
          transition={{ delay: 0.4 }}
          className="lg:col-span-2 space-y-6"
        >
          <div className="h-96 rounded-xl bg-card border border-white/5 p-6 relative overflow-hidden group">
             <div className="absolute top-0 right-0 p-4 opacity-10 group-hover:opacity-20 transition-opacity">
               <Brain className="w-32 h-32 text-secondary" />
             </div>
             <h3 className="text-xl font-bold flex items-center gap-2 mb-4">
               <Lightbulb className="w-5 h-5 text-secondary" /> AI Insights Feed
             </h3>
             <div className="space-y-4">
               <div className="p-4 rounded-lg bg-black/40 border border-secondary/20 border-l-4 border-l-secondary">
                 <p className="text-sm font-medium">New research paper identified matching your active goal: "Quantum Machine Learning". Would you like me to summarize it?</p>
               </div>
               <div className="p-4 rounded-lg bg-black/40 border border-primary/20 border-l-4 border-l-primary">
                 <p className="text-sm font-medium">Your productivity score is in the top 5% this week. Keep up the momentum!</p>
               </div>
             </div>
          </div>
        </motion.div>

        {/* Right Column - Status */}
        <motion.div 
          initial={{ opacity: 0, x: 20 }}
          animate={{ opacity: 1, x: 0 }}
          transition={{ delay: 0.5 }}
          className="space-y-6"
        >
          <div className="h-full rounded-xl bg-card border border-white/5 p-6">
            <h3 className="text-xl font-bold flex items-center gap-2 mb-6">
              <Zap className="w-5 h-5 text-accent" /> Agent Status
            </h3>
            <div className="space-y-4">
               {["Researcher Agent", "Coder Agent", "Planner Agent"].map((agent, i) => (
                 <div key={agent} className="flex items-center justify-between p-3 rounded-lg bg-black/30 border border-white/5">
                   <span className="text-sm">{agent}</span>
                   <span className="flex items-center gap-2 text-xs text-secondary bg-secondary/10 px-2 py-1 rounded-full border border-secondary/20">
                     <span className="w-2 h-2 rounded-full bg-secondary animate-pulse" /> Idle
                   </span>
                 </div>
               ))}
            </div>

            <h3 className="text-xl font-bold flex items-center gap-2 mt-8 mb-6">
              <Clock className="w-5 h-5 text-primary" /> Upcoming Deadlines
            </h3>
            <div className="space-y-4">
               <div className="p-3 rounded-lg bg-black/30 border border-white/5">
                 <p className="text-sm">Finish System Architecture Draft</p>
                 <p className="text-xs text-primary mt-1">Tomorrow, 10:00 AM</p>
               </div>
            </div>
          </div>
        </motion.div>
      </div>
    </div>
  );
}
