import React from 'react'
import { Link, useLocation } from 'react-router-dom'

function NavLink({ to, children }) {
  const loc = useLocation()
  const active = loc.pathname === to
  return (
    <Link
      to={to}
      className={
        'rounded-md px-3 py-2 text-sm font-medium ' +
        (active
          ? 'bg-slate-900 text-white'
          : 'text-slate-700 hover:bg-slate-200 hover:text-slate-900')
      }
    >
      {children}
    </Link>
  )
}

export default function AppShell({ children }) {
  return (
    <div className="min-h-full">
      <header className="sticky top-0 z-10 border-b border-slate-200 bg-white/80 backdrop-blur">
        <div className="mx-auto flex max-w-6xl items-center justify-between px-4 py-3">
          <div className="flex items-center gap-3">
            <div className="h-9 w-9 rounded-xl bg-slate-900" />
            <div>
              <div className="text-sm font-semibold text-slate-900">Study Material Assistant</div>
              <div className="text-xs text-slate-500">RAG-powered summaries & chat</div>
            </div>
          </div>
          <nav className="flex items-center gap-1">
            <NavLink to="/upload">Upload</NavLink>
            <NavLink to="/dashboard">Dashboard</NavLink>
            <NavLink to="/chat">Chat</NavLink>
          </nav>
        </div>
      </header>

      <main className="mx-auto max-w-6xl px-4 py-8">{children}</main>

      <footer className="border-t border-slate-200 py-6 text-center text-xs text-slate-500">
        Built with FastAPI + LangChain + Chroma + React
      </footer>
    </div>
  )
}
