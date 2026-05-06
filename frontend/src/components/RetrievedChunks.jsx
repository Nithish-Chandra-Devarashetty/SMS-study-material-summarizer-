import React from 'react'

export default function RetrievedChunks({ retrieved }) {
  if (!retrieved?.length) return null

  return (
    <div className="mt-4 rounded-2xl border border-slate-200 bg-white p-4 shadow-sm">
      <div className="mb-2 text-sm font-semibold text-slate-900">Retrieved context</div>
      <div className="space-y-3">
        {retrieved.map((r, idx) => (
          <div key={idx} className="rounded-xl border border-slate-200 bg-slate-50 p-3">
            <div className="flex items-center justify-between text-xs text-slate-600">
              <div className="font-medium text-slate-800">chunk:{r.chunk_id}</div>
              <div>page {r.metadata?.page_number ?? '-'} • score {Number(r.score).toFixed(3)}</div>
            </div>
            <pre className="mt-2 whitespace-pre-wrap text-xs leading-5 text-slate-700">{r.content}</pre>
          </div>
        ))}
      </div>
    </div>
  )
}
