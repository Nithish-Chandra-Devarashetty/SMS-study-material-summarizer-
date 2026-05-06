import React, { useState } from 'react'
import { useNavigate } from 'react-router-dom'
import Card from '../components/Card'
import FileDropzone from '../components/FileDropzone'
import Spinner from '../components/Spinner'
import { uploadDocument } from '../services/documentsApi'
import { useAppStore } from '../hooks/useAppStore'

export default function UploadPage() {
  const navigate = useNavigate()
  const [state, actions] = useAppStore()
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')

  async function onFile(file) {
    setError('')
    setLoading(true)
    try {
      const doc = await uploadDocument(file)
      actions.setDocument(doc)
      navigate('/dashboard')
    } catch (e) {
      const msg = e?.response?.data?.detail || e?.message || 'Upload failed'
      setError(String(msg))
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="grid gap-6 md:grid-cols-2">
      <Card
        title="Upload study material"
        subtitle="Upload a PDF/DOCX/PPTX. We'll index it with embeddings, then generate a summary and topics."
      >
        <FileDropzone onFile={onFile} accept=".pdf,.docx,.ppt,.pptx" />
        <div className="mt-4">
          {loading ? <Spinner label="Processing document (extract → chunk → embed → summarize)…" /> : null}
          {error ? <div className="mt-2 text-sm text-red-600">{error}</div> : null}
        </div>
      </Card>

      <Card title="How it works" subtitle="RAG pipeline used in this app">
        <ol className="list-decimal space-y-2 pl-5 text-sm text-slate-700">
          <li>Extract text (PyMuPDF / DOCX / PPTX)</li>
          <li>Clean text</li>
          <li>Chunk (800 chars, 150 overlap)</li>
          <li>Embed with <span className="font-mono">text-embedding-3-small</span></li>
          <li>Store in ChromaDB with metadata</li>
          <li>Summarize + extract topics with <span className="font-mono">gpt-4.1</span></li>
          <li>Chat uses semantic retrieval; answers are grounded in retrieved chunks</li>
        </ol>
        {state.document ? (
          <div className="mt-4 rounded-xl bg-slate-50 p-3 text-xs text-slate-700">
            Current document: <span className="font-medium">{state.document.filename}</span>
          </div>
        ) : null}
      </Card>
    </div>
  )
}
