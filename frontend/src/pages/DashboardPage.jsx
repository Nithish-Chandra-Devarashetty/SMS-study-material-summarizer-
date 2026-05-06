import React from 'react'
import { Link } from 'react-router-dom'
import Card from '../components/Card'
import TopicsSidebar from '../components/TopicsSidebar'
import { useAppStore } from '../hooks/useAppStore'

export default function DashboardPage() {
  const [state] = useAppStore()
  const doc = state.document

  return (
    <div className="grid gap-6 lg:grid-cols-[320px,1fr]">
      <TopicsSidebar topics={doc?.topics} />

      <div className="space-y-6">
        <Card
          title={doc ? `Summary • ${doc.filename}` : 'No document uploaded'}
          subtitle={doc ? `Indexed ${doc.chunks_indexed} chunks • uploaded ${doc.upload_timestamp}` : 'Go to Upload to start'}
          right={
            doc ? (
              <Link
                to="/chat"
                className="rounded-lg bg-slate-900 px-3 py-2 text-sm font-medium text-white hover:bg-slate-800"
              >
                Chat with doc
              </Link>
            ) : (
              <Link
                to="/upload"
                className="rounded-lg bg-slate-900 px-3 py-2 text-sm font-medium text-white hover:bg-slate-800"
              >
                Upload
              </Link>
            )
          }
        >
          {doc ? (
            <div className="prose prose-slate max-w-none">
              <p className="whitespace-pre-wrap text-sm leading-6 text-slate-800">{doc.summary}</p>
            </div>
          ) : (
            <div className="text-sm text-slate-600">No summary yet.</div>
          )}
        </Card>

        {doc ? (
          <Card title="Tips" subtitle="Get better results">
            <ul className="list-disc space-y-2 pl-5 text-sm text-slate-700">
              <li>Ask specific questions (“Explain X”, “List steps for Y”, “Compare A vs B”).</li>
              <li>If the answer is missing, check the retrieved context chunks shown in Chat.</li>
            </ul>
          </Card>
        ) : null}
      </div>
    </div>
  )
}
