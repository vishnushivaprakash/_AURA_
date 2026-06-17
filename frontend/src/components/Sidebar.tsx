"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import { motion } from "framer-motion";
import {
  LayoutDashboard,
  MessageSquare,
  BookOpen,
  GraduationCap,
  Briefcase,
  Code2,
  Mic,
  Target,
  Network,
  Database,
  BarChart3,
  Settings,
} from "lucide-react";
import clsx from "clsx";

const navItems = [
  { name: "Dashboard", href: "/", icon: LayoutDashboard },
  { name: "AI Assistant", href: "/assistant", icon: MessageSquare },
  { name: "Research Hub", href: "/research", icon: BookOpen },
  { name: "Academic Hub", href: "/academic", icon: GraduationCap },
  { name: "Career Hub", href: "/career", icon: Briefcase },
  { name: "Coding Studio", href: "/coding", icon: Code2 },
  { name: "Interview Simulator", href: "/interview", icon: Mic },
  { name: "Goal Planner", href: "/goals", icon: Target },
  { name: "Knowledge Graph", href: "/graph", icon: Network },
  { name: "Memory Vault", href: "/memory", icon: Database },
  { name: "Analytics", href: "/analytics", icon: BarChart3 },
  { name: "Settings", href: "/settings", icon: Settings },
];

export function Sidebar() {
  const pathname = usePathname();

  return (
    <div className="flex flex-col h-full w-64 bg-card border-r border-border bg-opacity-50 backdrop-blur-md">
      <div className="flex items-center justify-center h-16 border-b border-border">
        <h1 className="text-2xl font-bold text-transparent bg-clip-text bg-gradient-to-r from-primary to-secondary">
          AURA-X
        </h1>
      </div>
      <nav className="flex-1 overflow-y-auto py-4">
        <ul className="space-y-1 px-2">
          {navItems.map((item) => {
            const isActive = pathname === item.href;
            const Icon = item.icon;

            return (
              <li key={item.name}>
                <Link
                  href={item.href}
                  className={clsx(
                    "flex items-center px-4 py-3 text-sm font-medium rounded-md transition-all duration-200 group relative",
                    isActive
                      ? "text-primary bg-primary/10"
                      : "text-muted-foreground hover:text-foreground hover:bg-white/5"
                  )}
                >
                  {isActive && (
                    <motion.div
                      layoutId="sidebar-active"
                      className="absolute inset-0 border border-primary/50 bg-primary/10 rounded-md shadow-[0_0_15px_rgba(0,229,255,0.15)]"
                      initial={false}
                      transition={{
                        type: "spring",
                        stiffness: 300,
                        damping: 30,
                      }}
                    />
                  )}
                  <Icon
                    className={clsx(
                      "mr-3 h-5 w-5 z-10 transition-colors",
                      isActive ? "text-primary" : "text-muted-foreground group-hover:text-primary/70"
                    )}
                  />
                  <span className="z-10">{item.name}</span>
                </Link>
              </li>
            );
          })}
        </ul>
      </nav>
      <div className="p-4 border-t border-border">
        <div className="flex items-center gap-3">
          <div className="h-8 w-8 rounded-full bg-gradient-to-tr from-primary to-accent flex items-center justify-center text-xs font-bold text-black shadow-[0_0_10px_rgba(139,92,246,0.5)]">
            AX
          </div>
          <div className="flex flex-col">
            <span className="text-sm font-medium text-foreground">User</span>
            <span className="text-xs text-muted-foreground">Admin</span>
          </div>
        </div>
      </div>
    </div>
  );
}
