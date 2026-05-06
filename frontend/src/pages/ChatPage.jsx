import React, { useMemo, useState } from 'react'
import Card from '../components/Card'
import TopicsSidebar from '../components/TopicsSidebar'
import ChatThread from '../components/ChatThread'
import Spinner from '../components/Spinner'
import RetrievedChunks from '../components/RetrievedChunks'
import { askQuestion } from '../services/chatApi'
import { useAppStore } from '../hooks/useAppStore'

export default function ChatPage() {
  const [state, actions] = useAppStore()
  const doc = state.document

  const [question, setQuestion] = useState('')
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')
  const [lastRetrieved, setLastRetrieved] = useState([])

  const messages = useMemo(() => state.chat, [state.chat])

  async function onSend(e) {
    e.preventDefault()
    setError('')
    if (!doc?.document_id) {
      setError('Upload a document first.')
      return
    }
    if (!question.trim()) return

    const userMsg = { role: 'user', content: question.trim() }
    actions.appendChat(userMsg)
    setQuestion('')
    setLoading(true)

    try {
      const res = await askQuestion({
        documentId: doc.document_id,
        question: userMsg.content,
        history: messages.map((m) => ({ role: m.role, content: m.content })),
      })
      actions.appendChat({ role: 'assistant', content: res.answer })
      setLastRetrieved(res.retrieved || [])
    } catch (e2) {
      const msg = e2?.response?.data?.detail || e2?.message || 'Chat failed'
      setError(String(msg))
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="grid gap-6 lg:grid-cols-[320px,1fr]">
      <TopicsSidebar topics={doc?.topics} />

      <div className="space-y-4">
        <Card
          title={doc ? `Chat • ${doc.filename}` : 'Chat'}
          subtitle="Answers are grounded in retrieved chunks from your uploaded document."
          right={
            <button
              className="rounded-lg border border-slate-200 bg-white px-3 py-2 text-sm font-medium text-slate-700 hover:bg-slate-50"
              onClick={() => {
                actions.clearChat()
                setLastRetrieved([])
              }}
              type="button"
            >
              Clear
            </button>
          }
        >
          <ChatThread messages={messages.length ? messages : [{ role: 'assistant', content: 'Ask me anything about your document.' }]} />

          <form onSubmit={onSend} className="mt-4 flex gap-2">
            <input
              value={question}
              onChange={(e) => setQuestion(e.target.value)}
              placeholder="Ask a question…"
              className="flex-1 rounded-xl border border-slate-200 bg-white px-4 py-3 text-sm outline-none focus:border-slate-400"
            />
            <button
              disabled={loading}
              className="rounded-xl bg-slate-900 px-4 py-3 text-sm font-medium text-white hover:bg-slate-800 disabled:opacity-50"
            >
              Send
            </button>
          </form>

          <div className="mt-3">
            {loading ? <Spinner label="Retrieving chunks + generating answer…" /> : null}
            {error ? <div className="mt-2 text-sm text-red-600">{error}</div> : null}
          </div>

          <RetrievedChunks retrieved={lastRetrieved} />
        </Card>
      </div>
    </div>
  )
}
