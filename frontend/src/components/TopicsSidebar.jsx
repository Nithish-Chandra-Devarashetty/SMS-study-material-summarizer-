import React from 'react'

export default function TopicsSidebar({ topics }) {
  return (
    <div className="rounded-2xl border border-slate-200 bg-white p-4 shadow-sm">
      <div className="mb-3 text-sm font-semibold text-slate-900">Topics</div>
      {!topics?.length ? (
        <div className="text-sm text-slate-500">No topics yet. Upload a document first.</div>
      ) : (
        <div className="space-y-3">
          {topics.map((t, idx) => (
            <div key={idx}>
              <div className="text-sm font-medium text-slate-800">{t.title}</div>
              {!!t.subtopics?.length && (
                <ul className="mt-1 list-disc pl-5 text-xs leading-5 text-slate-600">
                  {t.subtopics.map((s, j) => (
                    <li key={j}>{s}</li>
                  ))}
                </ul>
              )}
            </div>
          ))}
        </div>
      )}
    </div>
  )
}
